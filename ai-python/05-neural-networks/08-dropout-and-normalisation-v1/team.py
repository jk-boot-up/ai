"""Dropout and normalisation by hand: no player is indispensable, and everybody speaks equally loudly."""

from dataclasses import dataclass, field

import numpy as np


@dataclass
class Dropout:
    """While learning, each neuron stays at home with a chance of `share`. The others speak louder, so that the sum stays the same."""

    share: float
    rng: np.random.Generator
    mask: np.ndarray | None = None

    def forward(self, x: np.ndarray, learning: bool) -> np.ndarray:
        if not learning or self.share == 0:
            self.mask = None
            return x
        self.mask = (self.rng.random(x.shape) >= self.share) / (1 - self.share)
        return x * self.mask

    def backward(self, blame: np.ndarray) -> np.ndarray:
        """Whoever stayed at home gets no blame."""
        return blame if self.mask is None else blame * self.mask


@dataclass
class BatchNorm:
    """Gives every neuron the average 0 and the spread 1 within a handful, and then two learned numbers: how loud, and how far shifted."""

    size: int
    keep: float = 0.9
    params: list[np.ndarray] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.params = [np.ones(self.size), np.zeros(self.size)]
        self.mean, self.var = np.zeros(self.size), np.ones(self.size)

    def forward(self, x: np.ndarray, learning: bool) -> np.ndarray:
        """In the exam there is perhaps only one example. Then the averages that were remembered while learning are used."""
        loud, shift = self.params
        if learning:
            m, v = x.mean(axis=0), x.var(axis=0)
            self.mean = self.keep * self.mean + (1 - self.keep) * m
            self.var = self.keep * self.var + (1 - self.keep) * v
        else:
            m, v = self.mean, self.var
        self.wide = np.sqrt(v + 1e-5)
        self.z = (x - m) / self.wide
        return loud * self.z + shift

    def backward(self, blame: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
        """The blame for the inputs, and the slopes of the two learned numbers. Every example also moved the average of the others."""
        n, own = len(blame), blame * self.params[0]
        back = (own - own.mean(axis=0) - self.z * (own * self.z).sum(axis=0) / n) / self.wide
        return back, [(blame * self.z).sum(axis=0), blame.sum(axis=0)]


def layer_norm(x: np.ndarray) -> np.ndarray:
    """The same idea, but within each single example. It does not need a handful, so language models use it."""
    return (x - x.mean(axis=1, keepdims=True)) / np.sqrt(x.var(axis=1, keepdims=True) + 1e-5)


class Net:
    """Two hidden layers for yes or no, each with an optional norm before the bend and dropout after it."""

    def __init__(self, inputs: int, hidden: int, share: float = 0.0, norm: bool = False, start: float | None = None, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        sizes = [inputs, hidden, hidden, 1]
        self.W = [rng.normal(0, np.sqrt(2 / a) if start is None else start, (a, b)) for a, b in zip(sizes, sizes[1:], strict=False)]
        self.b = [np.zeros(s) for s in sizes[1:]]
        self.norms = [BatchNorm(hidden) if norm else None for _ in range(2)]
        self.drops = [Dropout(share, rng) for _ in range(2)]

    def forward(self, X: np.ndarray, learning: bool = False) -> np.ndarray:
        self.seen, self.z = [X], []
        for i in range(2):
            z = self.seen[-1] @ self.W[i] + self.b[i]
            z = self.norms[i].forward(z, learning) if self.norms[i] else z
            self.z.append(z)
            self.seen.append(self.drops[i].forward(np.maximum(z, 0), learning))
        return 1 / (1 + np.exp(-np.clip(self.seen[-1] @ self.W[2] + self.b[2], -50, 50)))

    def step(self, X: np.ndarray, y: np.ndarray, rate: float) -> None:
        """Forwards while learning, back, and one small step."""
        blame = (self.forward(X, learning=True) - y) / len(y)
        for i in (2, 1, 0):
            down, side = self.seen[i].T @ blame, blame.sum(axis=0)
            if i:
                blame = self.drops[i - 1].backward(blame @ self.W[i].T) * (self.z[i - 1] > 0)
            self.W[i] -= rate * down
            self.b[i] -= rate * side
            if i and self.norms[i - 1]:
                blame, slopes = self.norms[i - 1].backward(blame)
                for p, s in zip(self.norms[i - 1].params, slopes, strict=True):
                    p -= rate * s

    def right(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean((self.forward(X) > 0.5) == y))

    def loss(self, X: np.ndarray, y: np.ndarray) -> float:
        p = self.forward(X)
        return float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12)))
