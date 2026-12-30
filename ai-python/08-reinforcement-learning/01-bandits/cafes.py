"""Which of three cafes is best? Ways to choose between what you know and what you might be missing."""

import math
from dataclasses import dataclass, field

import numpy as np

CAFES = {"Anna's": 0.50, "Blue Door": 0.60, "Corner": 0.75}      # the true chance of a good visit, which nobody knows


@dataclass
class Guest:
    """Remembers for each cafe how often they were there, and how often it was good."""

    cafes: int
    rng: np.random.Generator
    visits: np.ndarray = field(init=False)
    good: np.ndarray = field(init=False)

    def __post_init__(self) -> None:
        self.visits, self.good = np.zeros(self.cafes, int), np.zeros(self.cafes)

    def average(self) -> np.ndarray:
        """The share of good visits. A cafe that was never tried counts as wonderful, so that it is tried once."""
        return np.where(self.visits > 0, self.good / np.maximum(self.visits, 1), np.inf)

    def choose(self) -> int:
        raise NotImplementedError

    def learn(self, cafe: int, was_good: float) -> None:
        self.visits[cafe] += 1
        self.good[cafe] += was_good


class Loyal(Guest):
    """Tries each cafe once, and then always goes where it was best so far."""

    def choose(self) -> int:
        return int(self.average().argmax())


@dataclass
class Curious(Guest):
    """Epsilon-greedy: mostly the best one, but sometimes any other."""

    share: float = 0.1

    def choose(self) -> int:
        return int(self.rng.integers(self.cafes)) if self.rng.random() < self.share else int(self.average().argmax())


class Hopeful(Guest):
    """UCB: gives every cafe the benefit of the doubt. The fewer visits, the larger the bonus."""

    def choose(self) -> int:
        bonus = np.sqrt(2 * math.log(self.visits.sum() + 1) / np.maximum(self.visits, 1))
        return int((self.average() + bonus).argmax())


class Imaginative(Guest):
    """Thompson: imagines for each cafe how good it could be, given what was seen, and goes to the best one it has imagined."""

    def choose(self) -> int:
        return int(self.rng.beta(1 + self.good, 1 + self.visits - self.good).argmax())


GUESTS = {"loyal": Loyal, "curious": Curious, "hopeful": Hopeful, "imaginative": Imaginative}


def year(kind: type[Guest], days: int, seed: int, chances: tuple[float, ...] = tuple(CAFES.values())) -> tuple[Guest, np.ndarray]:
    """Goes to a cafe every day. Returns the guest, and how much was missed after each day compared with always the best one."""
    rng = np.random.default_rng(seed)
    guest, missed = kind(len(chances), rng), np.empty(days)
    for d in range(days):
        c = guest.choose()
        guest.learn(c, float(rng.random() < chances[c]))
        missed[d] = max(chances) - chances[c]
    return guest, missed.cumsum()
