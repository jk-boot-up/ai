"""Each helper corrects the one before: small trees that learn what is still wrong."""

from dataclasses import dataclass, field

import numpy as np


@dataclass(frozen=True)
class Stump:
    """The smallest tree there is: one question, and one number for each side."""

    column: int
    place: float
    left: float
    right: float

    def __call__(self, X: np.ndarray) -> np.ndarray:
        return np.where(X[:, self.column] <= self.place, self.left, self.right)


def best_stump(X: np.ndarray, wrong: np.ndarray) -> Stump:
    """The question and the two numbers that take away most of what is still wrong. O(columns * n log n)."""
    best, answer = -np.inf, Stump(0, np.inf, float(wrong.mean()), 0.0)
    n, total = len(wrong), wrong.sum()
    for column in range(X.shape[1]):
        order = np.argsort(X[:, column], kind="stable")
        v, left = X[order, column], np.cumsum(wrong[order])[:-1]
        k = np.arange(1, n)
        gain = left**2 / k + (total - left) ** 2 / (n - k)
        gain[v[1:] == v[:-1]] = -np.inf
        i = int(np.argmax(gain))
        if gain[i] > best:
            best = gain[i]
            answer = Stump(column, float((v[i] + v[i + 1]) / 2), float(left[i] / (i + 1)), float((total - left[i]) / (n - i - 1)))
    return answer


@dataclass
class Boosting:
    """The answer is the average, plus a small part of what each helper says."""

    helpers: int = 100
    rate: float = 0.1
    start: float = 0.0
    team: list[Stump] = field(default_factory=list)

    def fit(self, X: np.ndarray, y: np.ndarray) -> Boosting:
        """Every helper looks only at the mistakes that are left. One must wait for the other, so this cannot be done at the same time."""
        self.start, self.team = float(y.mean()), []
        answer = np.full(len(y), self.start)
        for _ in range(self.helpers):
            helper = best_stump(X, y - answer)
            answer += self.rate * helper(X)
            self.team.append(helper)
        return self

    def predict(self, X: np.ndarray, helpers: int | None = None) -> np.ndarray:
        return self.start + self.rate * sum((h(X) for h in self.team[:helpers]), np.zeros(len(X)))


def mistake(said: np.ndarray, truth: np.ndarray) -> float:
    """The mean of the plain mistakes, in the unit of the answer."""
    return float(np.abs(said - truth).mean())
