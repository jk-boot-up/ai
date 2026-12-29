"""How sure is a positive test? Counting people, the rule of Bayes, and trying it out."""

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Checkup:
    """How common an illness is, how many ill people the test finds, and how many healthy ones it alarms for nothing."""

    ill: float
    found: float
    false_alarm: float


def count_people(test: Checkup, people: int) -> dict[str, float]:
    """Sorts people into the four groups that every yes or no test has."""
    ill = people * test.ill
    healthy = people - ill
    return {"ill and found": ill * test.found, "ill and missed": ill * (1 - test.found),
            "healthy but alarmed": healthy * test.false_alarm, "healthy and calm": healthy * (1 - test.false_alarm)}


def ill_if_positive(test: Checkup) -> float:
    """The rule of Bayes: of all positive tests, how many come from ill people? 0 if nobody is ever positive."""
    from_ill = test.ill * test.found
    from_healthy = (1 - test.ill) * test.false_alarm
    return from_ill / (from_ill + from_healthy) if from_ill + from_healthy else 0.0


def after_another_positive(test: Checkup) -> float:
    """The answer of the first test becomes the starting point of another, independent one."""
    return ill_if_positive(Checkup(ill_if_positive(test), test.found, test.false_alarm))


def try_it_out(test: Checkup, people: int, seed: int) -> float:
    """Tests made-up people one by one, and returns how many of the positive ones are ill. O(people)."""
    rng = random.Random(seed)
    positive = really_ill = 0
    for _ in range(people):
        ill = rng.random() < test.ill
        if rng.random() < (test.found if ill else test.false_alarm):
            positive += 1
            really_ill += ill
    return really_ill / positive if positive else 0.0
