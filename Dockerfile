FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN --mount=type=bind,source=.wheels,target=/wheels pip install --no-index --find-links=/wheels --no-cache-dir --require-hashes --only-binary=:all: -r requirements.txt
COPY core core
COPY config config
COPY templates templates
COPY tests tests
RUN chmod -R a+rX /app
USER 10001:10001
CMD ["gunicorn","--no-control-socket","--bind","0.0.0.0:8000","config.web:application"]
