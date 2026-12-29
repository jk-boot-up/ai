"""How good is a smoke alarm? Four counts, and the measures that are made of them."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Counts:
    """found: fire and alarm. false_alarm: no fire, but alarm. missed: fire, but no alarm. calm: neither."""

    found: int
    false_alarm: int
    missed: int
    calm: int

    @property
    def right(self) -> float:
        """Accuracy: the share of right answers. It misleads when fires are rare."""
        return (self.found + self.calm) / (self.found + self.false_alarm + self.missed + self.calm)

    @property
    def precision(self) -> float:
        """Of all alarms, how many were real?"""
        return self.found / (self.found + self.false_alarm) if self.found + self.false_alarm else 0.0

    @property
    def recall(self) -> float:
        """Of all fires, how many were found?"""
        return self.found / (self.found + self.missed) if self.found + self.missed else 0.0

    @property
    def f1(self) -> float:
        """One number for both, which is only high if both are high."""
        return 2 * self.precision * self.recall / (self.precision + self.recall) if self.found else 0.0


def count(smoke: list[float], fire: list[bool], limit: float) -> Counts:
    """The alarm rings when there is at least `limit` smoke."""
    rings = [s >= limit for s in smoke]
    pairs = list(zip(rings, fire, strict=True))
    return Counts(pairs.count((True, True)), pairs.count((True, False)), pairs.count((False, True)), pairs.count((False, False)))


def roc(smoke: list[float], fire: list[bool]) -> list[tuple[float, float]]:
    """For every possible limit: the share of false alarms among quiet nights, and the share of fires found. O(n log n)."""
    fires, quiet = sum(fire), len(fire) - sum(fire)
    points, found, wrong, before = [(0.0, 0.0)], 0, 0, None
    for s, f in sorted(zip(smoke, fire, strict=True), reverse=True):
        if s != before and before is not None:
            points.append((wrong / quiet, found / fires))
        found, wrong, before = found + f, wrong + (not f), s
    return [*points, (1.0, 1.0)]


def area(points: list[tuple[float, float]]) -> float:
    """The area under this curve: the chance that a fire has more smoke than a quiet night. 0.5 is guessing, 1 is perfect."""
    return sum((x2 - x1) * (y1 + y2) / 2 for (x1, y1), (x2, y2) in zip(points, points[1:], strict=False))


def cheapest(smoke: list[float], fire: list[bool], missed: float, false_alarm: float) -> float:
    """The limit with the smallest total damage."""
    def damage(limit: float) -> float:
        c = count(smoke, fire, limit)
        return c.missed * missed + c.false_alarm * false_alarm
    return min([*sorted(set(smoke)), max(smoke) + 1], key=damage)
