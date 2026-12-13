"""LH-17–23. Ratios stay exact until presentation."""
from dataclasses import dataclass
from fractions import Fraction
from typing import Literal

RULE_VERSION = "0.1"


@dataclass(frozen=True)
class Topic:
    target: int
    actual: int | None

    def __post_init__(self):
        if type(self.target) is not int or self.target <= 0:
            raise ValueError("Soll muss positiv und ganzzahlig sein.")
        if self.actual is not None and (type(self.actual) is not int or self.actual < 0):
            raise ValueError("IST muss ganzzahlig und nicht negativ sein.")

    @property
    def credit(self):
        return None if self.actual is None else min(self.target, self.actual)


@dataclass(frozen=True)
class Volunteer:
    topics: tuple[Topic, ...]
    active: bool = True
    # Only relevant, valid qualifications. Current takes priority.
    qualification: Literal["current", "older", None] = None

    @property
    def progress(self):
        if not self.topics or any(t.actual is None for t in self.topics):
            return None
        return Fraction(sum(t.credit for t in self.topics), sum(t.target for t in self.topics))


def summarize(people):
    active = [p for p in people if p.active]
    rated = [p for p in active if p.qualification != "older" and p.progress is not None]
    topics = [t for p in rated for t in p.topics]
    target = sum(t.target for t in topics)
    credit = sum(t.credit for t in topics)
    qualified = sum(p.qualification is not None for p in active)
    return dict(
        active=len(active), rated=len(rated), qualified=qualified,
        people=sum(p.progress for p in rated) / len(rated) if rated else None,
        hours=Fraction(credit, target) if target else None,
        quota=Fraction(qualified, len(active)) if active else None,
        target=target, credit=credit, deficit=target-credit,
        actual=sum(t.actual for t in topics),
        known_active=sum(t.actual for p in active for t in p.topics if t.actual is not None),
    )


def percent(ratio, digits=1):
    if ratio is None:
        return "Nicht bewertbar"
    if digits not in (0, 1, 2):
        raise ValueError("Ungültige Präzision")
    scale = 10**digits
    value = int(ratio * 100 * scale + Fraction(1, 2))
    if ratio < 1:
        value = min(value, 100 * scale - 1)
    whole, part = divmod(value, scale)
    return (f"{whole},{part:0{digits}d}" if digits else str(whole)) + " %"
