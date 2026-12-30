"""A whole training by hand: a network for ten digits, handfuls, rounds, and stopping in time."""

from collections.abc import Iterator
from dataclasses import dataclass, field

import numpy as np
from sklearn.datasets import load_digits


def digits(seed: int = 0) -> tuple[np.ndarray, ...]:
    """Digits for learning (1,197), for watching (300) and for the exam (300)."""
    X, y = load_digits(return_X_y=True)
    order = np.random.default_rng(seed).permutation(len(y))
    X, y = X[order] / 16, y[order]
    return X[:-600], y[:-600], X[-600:-300], y[-600:-300], X[-300:], y[-300:]


def shares(z: np.ndarray) -> np.ndarray:
    """Softmax: turns ten marks into ten shares that add up to 1."""
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


@dataclass
class Net:
    """One hidden layer with relu, and one share for each digit."""

    hidden: int = 32
    seed: int = 0
    params: list[np.ndarray] = field(default_factory=list)

    def __post_init__(self) -> None:
        rng = np.random.default_rng(self.seed)
        first, last = rng.normal(0, np.sqrt(2 / 64), (64, self.hidden)), rng.normal(0, np.sqrt(1 / self.hidden), (self.hidden, 10))
        self.params = [first, np.zeros(self.hidden), last, np.zeros(10)]

    def forward(self, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        W1, b1, W2, b2 = self.params
        H = np.maximum(X @ W1 + b1, 0)
        return H, shares(H @ W2 + b2)

    def loss(self, X: np.ndarray, y: np.ndarray) -> float:
        """The surprise about the right digit, on average."""
        return float(-np.log(self.forward(X)[1][np.arange(len(y)), y] + 1e-12).mean())

    def right(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean(self.forward(X)[1].argmax(axis=1) == y))

    def backward(self, X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
        """All slopes. For the shares, the blame is simply: what it said minus what is true."""
        H, p = self.forward(X)
        blame = p.copy()
        blame[np.arange(len(y)), y] -= 1
        blame /= len(y)
        back = (blame @ self.params[2].T) * (H > 0)
        return [X.T @ back, back.sum(axis=0), H.T @ blame, blame.sum(axis=0)]


def handfuls(n: int, size: int, rng: np.random.Generator) -> Iterator[np.ndarray]:
    """Mixes the examples like cards, and deals them in handfuls."""
    order = rng.permutation(n)
    for i in range(0, n, size):
        yield order[i : i + size]


@dataclass
class Report:
    known: list[float] = field(default_factory=list)
    watched: list[float] = field(default_factory=list)
    best_round: int = 0


def train(net: Net, X: np.ndarray, y: np.ndarray, X_watch: np.ndarray, y_watch: np.ndarray, rounds: int = 60,
          size: int = 32, rate: float = 0.1, patience: int = 10) -> Report:
    """Forwards, back, a small step, for every handful. After each round it looks at the watched digits.
    It keeps the best weights, and stops when nothing gets better."""
    rng = np.random.default_rng(net.seed)
    report, best = Report(), [p.copy() for p in net.params]
    for i in range(rounds):
        for part in handfuls(len(y), size, rng):
            for p, s in zip(net.params, net.backward(X[part], y[part]), strict=True):
                p -= rate * s
        report.known.append(net.loss(X, y))
        report.watched.append(net.loss(X_watch, y_watch))
        if report.watched[-1] <= min(report.watched):
            report.best_round, best = i, [p.copy() for p in net.params]
        elif i - report.best_round >= patience:
            break
    net.params = best
    return report
