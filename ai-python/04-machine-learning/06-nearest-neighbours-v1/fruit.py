"""Which fruit is this? Look at the most similar ones that are already known."""

import heapq
import math
from collections import Counter
from dataclasses import dataclass

Fruit = tuple[float, float]                # weight in grams, and how sweet it is from 0 to 10


@dataclass(frozen=True)
class Known:
    fruit: Fruit
    name: str


def distance(a: Fruit, b: Fruit) -> float:
    return math.dist(a, b)


def nearest(known: list[Known], new: Fruit, k: int) -> list[Known]:
    """The k known fruits that are most like the new one. O(n log k) with a heap; nothing is learned beforehand."""
    return heapq.nsmallest(k, known, key=lambda item: distance(item.fruit, new))


def guess(known: list[Known], new: Fruit, k: int = 5) -> str:
    """The most common name among the k nearest. If two names are equally common, the nearer one wins."""
    names = [item.name for item in nearest(known, new, k)]
    counts = Counter(names)
    return max(counts, key=lambda name: (counts[name], -names.index(name)))


@dataclass(frozen=True)
class Scale:
    """Brings every column to the range from 0 to 1, so that grams do not drown everything else."""

    low: Fruit
    high: Fruit

    @classmethod
    def of(cls, known: list[Known]) -> Scale:
        columns = list(zip(*(item.fruit for item in known), strict=True))
        return cls(tuple(map(min, columns)), tuple(map(max, columns)))

    def apply(self, fruit: Fruit) -> Fruit:
        return tuple((v - a) / (b - a) if b > a else 0.0 for v, a, b in zip(fruit, self.low, self.high, strict=True))


def right(known: list[Known], new: list[Known], k: int) -> float:
    return sum(guess(known, item.fruit, k) == item.name for item in new) / len(new)
