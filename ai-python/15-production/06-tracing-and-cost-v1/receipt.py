"""What did this answer cost? Every step writes down when it began, when it ended, and what it used."""

from contextlib import contextmanager
from dataclasses import dataclass, field

import numpy as np

READ, WRITE = 1.0, 5.0          # an example: thousandths of a cent for a word that is read, and for one that is written


@dataclass
class Step:
    name: str
    began: float
    ended: float = 0.0
    read: int = 0
    wrote: int = 0
    inside: list[Step] = field(default_factory=list)

    @property
    def took(self) -> float:
        return self.ended - self.began

    @property
    def own(self) -> float:
        """What this step alone costs, in cents."""
        return (self.read * READ + self.wrote * WRITE) / 1000

    @property
    def cost(self) -> float:
        """What it costs with everything that happened inside it."""
        return self.own + sum(s.cost for s in self.inside)

    def all(self) -> list[Step]:
        return [self] + [x for s in self.inside for x in s.all()]


class Trace:
    """Knows which step is open at the moment, and hangs new ones below it. The clock is moved by hand, so that everybody gets the same times."""

    def __init__(self) -> None:
        self.now, self.open, self.done = 0.0, [], []

    @contextmanager
    def step(self, name: str):
        s = Step(name, self.now)
        (self.open[-1].inside if self.open else self.done).append(s)
        self.open.append(s)
        try:
            yield s
        finally:                       # also if something goes wrong inside
            s.ended = self.now
            self.open.pop()

    def wait(self, seconds: float) -> None:
        self.now += seconds


class TooExpensive(Exception):
    """The purse is empty."""


def model(t: Trace, name: str, read: int, wrote: int) -> None:
    """Stands in for a paid model: takes time, and costs something for each word."""
    with t.step(name) as s:
        s.read, s.wrote = read, wrote
        t.wait(0.3 + wrote * 0.02)


def answer(t: Trace, rng: np.random.Generator, purse: float | None = None) -> Step:
    """One question to a help desk: search, write, check. If the check is not satisfied, it is written again, with everything so far in front of it."""
    with t.step("question") as whole:
        with t.step("search"):
            t.wait(0.2)
        pages, tries = int(rng.integers(2, 6)) * 400, 0
        hard = rng.random() < 0.06
        while True:
            tries += 1
            model(t, f"write, attempt {tries}", 300 + pages + 250 * (tries - 1), int(rng.integers(80, 200)))
            model(t, "check", 500, 5)
            if purse is not None and whole.cost > purse:
                raise TooExpensive
            if rng.random() > (0.93 if hard else 0.1) or tries == 30:
                return whole


def lines(s: Step, deep: int = 0) -> list[str]:
    """The receipt, step by step. What happened inside a step stands further to the right."""
    name = "  " * deep + s.name
    return [f"{name:<22} {s.took:>5.1f} s   {s.cost:>5.2f} cents"] + [x for i in s.inside for x in lines(i, deep + 1)]


def many(n: int, purse: float | None = None, seed: int = 0) -> tuple[list[Step], int]:
    """A whole day. How many questions had to be broken off, because they became too expensive?"""
    rng, t, stopped = np.random.default_rng(seed), Trace(), 0
    for _ in range(n):
        try:
            answer(t, rng, purse)
        except TooExpensive:
            stopped += 1
    return t.done, stopped
