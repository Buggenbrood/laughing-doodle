"""Read-only, synthetic Docker preview. No connection to operational data."""
import os
import secrets
from pathlib import Path
from django.core.wsgi import get_wsgi_application
from django.http import Http404
from django.shortcuts import render
from django.urls import path
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe
from core.calculations import Topic, Volunteer, percent, summarize

SECRET_KEY = secrets.token_urlsafe(64)
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
ROOT_URLCONF = __name__
MIDDLEWARE = ["django.middleware.security.SecurityMiddleware", "django.middleware.common.CommonMiddleware",
              "django.middleware.clickjacking.XFrameOptionsMiddleware"]
TEMPLATES = [{"BACKEND":"django.template.backends.django.DjangoTemplates",
              "DIRS":[Path(__file__).resolve().parents[1] / "templates"]}]
os.environ.setdefault("DJANGO_SETTINGS_MODULE", __name__)


def sample(count, hours, average, completed):
    # Distribute the T04 totals across synthetic people, including current Q.
    total = hours * 60
    remaining = total * count * average // 100 - completed * total
    amount, extra = divmod(remaining, count - completed)
    return ([Volunteer((Topic(total,total),), qualification='current')] * completed +
            [Volunteer((Topic(total,amount + (i < extra)),)) for i in range(count-completed)])


GROUPS = {"A":sample(5,100,90,3), "B":sample(10,200,60,4), "C":sample(20,300,30,2)}
COLORS = "B91C1C DC2626 EA580C F97316 F59E0B EAB308 C5C92D 84CC16 65A30D 16A34A 166534".split()


def color(ratio):
    index = min(int(ratio * 10), 9)
    a, b = [bytes.fromhex(c) for c in COLORS[index:index+2]]
    return "#" + bytes(round(x+(y-x)*(ratio*10-index)) for x,y in zip(a,b)).hex()


def metrics(people):
    s = summarize(people)
    for field in ("target", "credit", "actual", "deficit"):
        h, m = divmod(s[field], 60)
        s[field] = f"{h:,}:{m:02}".replace(",", ".")
    s["color"] = color(s["people"])
    s["width"] = float(s["people"]*100)
    for field in ("people","hours","quota"):
        s[field] = percent(s[field])
    return s


@require_safe
@never_cache
def dashboard(request, group=None):
    if group and group not in GROUPS:
        raise Http404
    selected = GROUPS[group] if group else sum(GROUPS.values(), [])
    return render(request,"dashboard.html",dict(
        group=group, summary=metrics(selected),
        groups={name:metrics(persons) for name,persons in GROUPS.items()}))


urlpatterns = [path("",dashboard),path("gruppe/<str:group>/",dashboard)]
application = get_wsgi_application()
