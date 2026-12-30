"""A memory with doors, by hand: it decides what to forget, what to write down, and what to say."""

import numpy as np


def squash(z: np.ndarray) -> np.ndarray:
    """A door: 0 is closed, 1 is open."""
    return 1 / (1 + np.exp(-np.clip(z, -50, 50)))


def notes(n: int, gap: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """The first day is important: +1 or -1. Then `gap` days of chatter follow. In the end, somebody asks about the first day.
    Two numbers for each day: what was said, and whether it was important."""
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    X = np.zeros((n, gap + 1, 2))
    X[:, 1:, 0] = rng.choice([-1.0, 1.0], (n, gap))
    X[:, 0, 0], X[:, 0, 1] = 2 * y - 1, 1
    return X, y


class Diary:
    """An LSTM. The diary c is only changed by the doors: forget something, and add something."""

    def __init__(self, inputs: int = 2, size: int = 8, open_at_first: float = 3.0, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.size = size
        self.W = rng.normal(0, 1 / np.sqrt(inputs + size), (inputs + size, 4 * size))
        self.b = np.concatenate([np.full(size, open_at_first), np.zeros(3 * size)])     # at first, the diary keeps everything
        self.V, self.c = rng.normal(0, 0.3, size), np.zeros(1)

    def read(self, X: np.ndarray) -> np.ndarray:
        """X: examples, days, inputs. Keeps everything that is needed for the way back."""
        n, days, _ = X.shape
        h, c, self.kept = np.zeros((n, self.size)), np.zeros((n, self.size)), []
        for t in range(days):
            x = np.concatenate([X[:, t], h], axis=1)
            keep, write, say, new = np.split(x @ self.W + self.b, 4, axis=1)
            keep, write, say, new = squash(keep), squash(write), squash(say), np.tanh(new)
            old, c = c, keep * c + write * new
            h = say * np.tanh(c)
            self.kept.append((x, keep, write, say, new, old, c))
        self.h = h
        return squash(h @ self.V + self.c)

    def slopes(self, X: np.ndarray, y: np.ndarray) -> tuple[list[np.ndarray], list[float]]:
        """The blame for the diary walks back through the keep door only. If that is open, nothing gets lost."""
        wrong = (self.read(X) - y) / len(y)
        dW, db = np.zeros_like(self.W), np.zeros_like(self.b)
        dV, dc = self.h.T @ wrong, np.array([wrong.sum()])
        blame_h, blame_c, arrived = wrong[:, None] * self.V, np.zeros_like(self.h), []
        for x, keep, write, say, new, old, c in reversed(self.kept):
            t = np.tanh(c)
            blame_c = blame_c + blame_h * say * (1 - t * t)
            z = np.concatenate([blame_c * old * keep * (1 - keep), blame_c * new * write * (1 - write),
                                blame_h * t * say * (1 - say), blame_c * write * (1 - new * new)], axis=1)
            dW += x.T @ z
            db += z.sum(axis=0)
            arrived.append(float(np.abs(blame_c).sum()))
            blame_h, blame_c = (z @ self.W.T)[:, -self.size :], blame_c * keep
        return [dW, db, dV, dc], arrived[::-1]

    def params(self) -> list[np.ndarray]:
        return [self.W, self.b, self.V, self.c]


class Plain:
    """The simple memory for comparison: everything is written anew each day."""

    def __init__(self, inputs: int = 2, size: int = 8, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.size = size
        self.W, self.b = rng.normal(0, 1 / np.sqrt(inputs + size), (inputs + size, size)), np.zeros(size)
        self.V, self.c = rng.normal(0, 0.3, size), np.zeros(1)

    def read(self, X: np.ndarray) -> np.ndarray:
        h, self.kept = np.zeros((len(X), self.size)), []
        for t in range(X.shape[1]):
            x = np.concatenate([X[:, t], h], axis=1)
            h = np.tanh(x @ self.W + self.b)
            self.kept.append((x, h))
        self.h = h
        return squash(h @ self.V + self.c)

    def slopes(self, X: np.ndarray, y: np.ndarray) -> tuple[list[np.ndarray], list[float]]:
        wrong = (self.read(X) - y) / len(y)
        dW, db, blame, arrived = np.zeros_like(self.W), np.zeros_like(self.b), wrong[:, None] * self.V, []
        for x, h in reversed(self.kept):
            arrived.append(float(np.abs(blame).sum()))
            z = blame * (1 - h * h)
            dW += x.T @ z
            db += z.sum(axis=0)
            blame = (z @ self.W.T)[:, -self.size :]
        return [dW, db, self.h.T @ wrong, np.array([wrong.sum()])], arrived[::-1]

    def params(self) -> list[np.ndarray]:
        return [self.W, self.b, self.V, self.c]


def learn(net: Diary | Plain, gap: int, steps: int = 400, rate: float = 0.02, seed: int = 0) -> float:
    """Trains with fresh notes in every step (with Adam), and returns the share of right answers on new ones."""
    speed, steep = [np.zeros_like(p) for p in net.params()], [np.zeros_like(p) for p in net.params()]
    for i in range(1, steps + 1):
        g, _ = net.slopes(*notes(32, gap, seed * 100_000 + i))
        size = np.sqrt(sum((v**2).sum() for v in g))
        for p, v, m, s in zip(net.params(), g, speed, steep, strict=True):
            v = v * min(1, 1 / (size + 1e-12))
            m += 0.1 * (v - m)
            s += 0.001 * (v * v - s)
            p -= rate * (m / (1 - 0.9**i)) / (np.sqrt(s / (1 - 0.999**i)) + 1e-8)
    X, y = notes(500, gap, 10**9)
    return float(np.mean((net.read(X) > 0.5) == y))
