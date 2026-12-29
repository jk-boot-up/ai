"""The widest street between two villages: a linear support vector machine, learned by walking downhill."""

from dataclasses import dataclass, field

import numpy as np


@dataclass
class Street:
    """The middle of the street is where w*x + b = 0, and its edges are where this is +1 and -1. `strict` is the price for a house on the street."""

    strict: float = 10.0
    w: np.ndarray = field(default_factory=lambda: np.zeros(2))
    b: float = 0.0

    def side(self, X: np.ndarray) -> np.ndarray:
        """Above 0: one village. Below 0: the other one. Between -1 and 1: on the street."""
        return X @ self.w + self.b

    def cost(self, X: np.ndarray, y: np.ndarray) -> float:
        """A narrow street costs, and every house that stands on the street or on the wrong side costs too (hinge loss)."""
        return float(self.w @ self.w / 2 + self.strict * np.maximum(0, 1 - y * self.side(X)).mean())

    def fit(self, X: np.ndarray, y: np.ndarray, steps: int = 40_000) -> Street:
        """y is +1 or -1. Only houses on the street push; all others are ignored. O(steps * n). The answer is the average of the later steps."""
        self.w, self.b = np.zeros(X.shape[1]), 0.0
        total_w, total_b, count = np.zeros(X.shape[1]), 0.0, 0
        middle = X.mean(axis=0)
        Z = X - middle
        for t in range(1, steps + 1):
            near = y * (Z @ self.w + self.b) < 1
            rate = 1 / (t + 10)
            self.w = self.w - rate * (self.w - self.strict * (y[near] @ Z[near]) / len(y))
            self.b += rate * self.strict * y[near].sum() / len(y)
            if t > steps // 2:
                total_w, total_b, count = total_w + self.w, total_b + self.b, count + 1
        self.w, self.b = total_w / count, total_b / count
        self.b -= float(self.w @ middle)
        return self

    @property
    def width(self) -> float:
        return float(2 / np.linalg.norm(self.w))

    def at_the_edge(self, X: np.ndarray, y: np.ndarray, slack: float = 0.05) -> np.ndarray:
        """The support vectors: the houses at the edge of the street or on it. Only they decide where it runs."""
        return np.flatnonzero(y * self.side(X) <= 1 + slack)


def lift(X: np.ndarray) -> np.ndarray:
    """Adds a height to each point: the squared distance from the middle. A ring around a village becomes a high plateau."""
    return np.column_stack([X, (X**2).sum(axis=1)])
