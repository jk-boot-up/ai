"""Will this customer leave? A line that is bent into a chance between 0 and 1."""

import math
from dataclasses import dataclass, field

Customer = tuple[float, ...]


def squash(z: float) -> float:
    """The sigmoid: turns any number into one between 0 and 1. Far below zero gives nearly 0, zero gives one half."""
    return 1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z))


@dataclass
class Leaving:
    """weights and start are learned by walking downhill on the average surprise (the cross-entropy)."""

    weights: list[float] = field(default_factory=list)
    start: float = 0.0
    losses: list[float] = field(default_factory=list)

    def chance(self, customer: Customer) -> float:
        return squash(sum(w * x for w, x in zip(self.weights, customer, strict=True)) + self.start)

    def loss(self, customers: list[Customer], left: list[bool]) -> float:
        """How surprised the model is, on average, by what really happened."""
        total = 0.0
        for customer, truth in zip(customers, left, strict=True):
            p = min(max(self.chance(customer), 1e-12), 1 - 1e-12)
            total -= math.log(p if truth else 1 - p)
        return total / len(customers)

    def learn(self, customers: list[Customer], left: list[bool], rate: float = 0.5, steps: int = 500) -> Leaving:
        """Gradient descent. For each customer, the slope is simply (chance - truth) times what is known. O(steps * customers * facts)."""
        n, k = len(customers), len(customers[0])
        self.weights, self.start, self.losses = [0.0] * k, 0.0, []
        for _ in range(steps):
            self.losses.append(self.loss(customers, left))
            wrong = [self.chance(c) - t for c, t in zip(customers, left, strict=True)]
            self.weights = [w - rate * sum(e * c[j] for e, c in zip(wrong, customers, strict=True)) / n for j, w in enumerate(self.weights)]
            self.start -= rate * sum(wrong) / n
        return self

    def right(self, customers: list[Customer], left: list[bool], limit: float = 0.5) -> float:
        return sum((self.chance(c) >= limit) == t for c, t in zip(customers, left, strict=True)) / len(customers)
