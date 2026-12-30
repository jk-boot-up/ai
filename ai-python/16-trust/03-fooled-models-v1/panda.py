"""A picture that looks the same to us, and like something else to a model. Everything by hand, with small handwritten digits."""

import numpy as np
from sklearn.datasets import load_digits


def digits(n_test: int = 500, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """1,797 handwritten digits of 8 by 8 dots, from 0 for white to 1 for black."""
    d = load_digits()
    order = np.random.default_rng(seed).permutation(len(d.target))
    x, y = d.data[order] / 16, d.target[order]
    return x[n_test:], y[n_test:], x[:n_test], y[:n_test]


def shares(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)


class Net:
    """A small network with one hidden layer. It can also say in which direction each dot would have to change."""

    def __init__(self, hidden: int = 48, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.a, self.b = rng.normal(0, 0.15, (64, hidden)), rng.normal(0, 0.15, (hidden, 10))
        self.c, self.d = np.zeros(hidden), np.zeros(10)

    def sure(self, x: np.ndarray) -> np.ndarray:
        self.x, self.h = x, np.maximum(0, x @ self.a + self.c)
        return shares(self.h @ self.b + self.d)

    def says(self, x: np.ndarray) -> np.ndarray:
        return self.sure(x).argmax(1)

    def right(self, x: np.ndarray, y: np.ndarray) -> float:
        return float((self.says(x) == y).mean())

    def back(self, y: np.ndarray, p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        out = p.copy()
        out[np.arange(len(y)), y] -= 1
        return out, (out @ self.b.T) * (self.h > 0)

    def towards_wrong(self, x: np.ndarray, y: np.ndarray) -> np.ndarray:
        """The same calculation as in learning, but it goes on back to the picture: which way does each dot make the mistake larger?"""
        return self.back(y, self.sure(x))[1] @ self.a.T

    def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 60, pace: float = 0.3, handful: int = 64, tricks: float = 0, seed: int = 0) -> Net:
        """With `tricks`, each handful is also shown in its fooled form, with the right label."""
        rng = np.random.default_rng(seed)
        for _ in range(rounds):
            order = rng.permutation(len(x))
            for i in range(0, len(x), handful):
                bx, by = x[order[i:i + handful]], y[order[i:i + handful]]
                if tricks:
                    bx, by = np.vstack([bx, fool(self, bx, by, tricks)]), np.concatenate([by, by])
                out, inner = self.back(by, self.sure(bx))
                n = len(by)
                self.b -= pace * self.h.T @ out / n
                self.d -= pace * out.mean(0)
                self.a -= pace * bx.T @ inner / n
                self.c -= pace * inner.mean(0)
        return self


def fool(net: Net, x: np.ndarray, y: np.ndarray, much: float) -> np.ndarray:
    """Changes every dot by the same small amount, but each one in the worst direction."""
    return np.clip(x + much * np.sign(net.towards_wrong(x, y)), 0, 1)


def noise(x: np.ndarray, much: float, seed: int = 0) -> np.ndarray:
    """Changes every dot by the same amount, too, but in a random direction."""
    return np.clip(x + much * np.random.default_rng(seed).choice([-1, 1], x.shape), 0, 1)
