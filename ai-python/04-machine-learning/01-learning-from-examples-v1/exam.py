"""Learning from examples, and an honest exam: splitting data, two learners, and their marks."""

import random
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Example:
    """An apple: how red and how soft it is (0 to 10), and whether it tasted good."""

    red: float
    soft: float
    good: bool


def pick_apples(n: int, rng: random.Random, surprise: float = 0.1) -> list[Example]:
    """Red and firm apples are good. One apple in ten is a surprise."""
    apples = []
    for _ in range(n):
        red, soft = round(rng.uniform(0, 10), 1), round(rng.uniform(0, 10), 1)
        apples.append(Example(red, soft, (red > soft + 1) != (rng.random() < surprise)))
    return apples


def split(examples: list[Example], rng: random.Random, train: float = 0.6, check: float = 0.2) -> tuple[list[Example], list[Example], list[Example]]:
    """Shuffles, and deals three piles: one to learn from, one to choose with, one for the exam."""
    mixed = examples[:]
    rng.shuffle(mixed)
    a = round(len(mixed) * train)
    b = a + round(len(mixed) * check)
    return mixed[:a], mixed[a:b], mixed[b:]


@dataclass
class Memory:
    """Learns by heart. For an apple it has never seen, it says what is most common."""

    known: dict[tuple[float, float], bool] = field(default_factory=dict)
    usual: bool = False

    def learn(self, examples: list[Example]) -> Memory:
        self.known = {(e.red, e.soft): e.good for e in examples}
        self.usual = sum(e.good for e in examples) * 2 > len(examples)
        return self

    def guess(self, red: float, soft: float) -> bool:
        return self.known.get((red, soft), self.usual)


@dataclass
class Rule:
    """Learns one number: by how much must an apple be more red than soft? O(candidates * examples)."""

    margin: float = 0.0

    def learn(self, examples: list[Example]) -> Rule:
        candidates = [m / 2 for m in range(-20, 21)]
        self.margin = max(candidates, key=lambda m: sum((e.red > e.soft + m) == e.good for e in examples))
        return self

    def guess(self, red: float, soft: float) -> bool:
        return red > soft + self.margin


def mark(learner: Memory | Rule, examples: list[Example]) -> float:
    """The share of right answers."""
    return sum(learner.guess(e.red, e.soft) == e.good for e in examples) / len(examples)
