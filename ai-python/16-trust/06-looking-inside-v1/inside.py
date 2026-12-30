"""What a single unit has learned: looking into a small network for handwritten digits."""

import numpy as np
from sklearn.datasets import load_digits


def digits(n_test: int = 500, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    d = load_digits()
    order = np.random.default_rng(seed).permutation(len(d.target))
    x, y = d.data[order] / 16, d.target[order]
    return x[n_test:], y[n_test:], x[:n_test], y[:n_test]


class Net:
    """64 dots, 24 units in the middle, and 10 answers. The units can be looked at, and switched off."""

    def __init__(self, units: int = 24, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.a, self.b = rng.normal(0, 0.15, (64, units)), rng.normal(0, 0.15, (units, 10))
        self.c, self.d = np.zeros(units), np.zeros(10)

    def units(self, x: np.ndarray) -> np.ndarray:
        """How loudly does each unit call for each picture?"""
        return np.maximum(0, x @ self.a + self.c)

    def points(self, x: np.ndarray, off: list[int] = ()) -> np.ndarray:
        h = self.units(x)
        h[:, list(off)] = 0
        return h @ self.b + self.d

    def right(self, x: np.ndarray, y: np.ndarray, off: list[int] = ()) -> float:
        return float((self.points(x, off).argmax(1) == y).mean())

    def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 80, pace: float = 0.3, handful: int = 64, seed: int = 0, calm: float = 1e-3) -> Net:
        rng = np.random.default_rng(seed)
        for _ in range(rounds):
            order = rng.permutation(len(x))
            for i in range(0, len(x), handful):
                bx, by = x[order[i:i + handful]], y[order[i:i + handful]]
                h = self.units(bx)
                z = h @ self.b + self.d
                p = np.exp(z - z.max(1, keepdims=True))
                p /= p.sum(1, keepdims=True)
                p[np.arange(len(by)), by] -= 1
                inner = (p @ self.b.T) * (h > 0)
                self.b -= pace * (h.T @ p / len(by) + calm * self.b)
                self.a -= pace * (bx.T @ inner / len(by) + calm * self.a)
                self.d -= pace * p.mean(0)
                self.c -= pace * inner.mean(0)
        return self


def loudest(net: Net, x: np.ndarray, unit: int, n: int = 50) -> np.ndarray:
    """The pictures for which a unit calls the loudest."""
    return np.argsort(-net.units(x)[:, unit], kind="stable")[:n]


def specialist(net: Net, x: np.ndarray, y: np.ndarray) -> tuple[int, int, float]:
    """The unit that is most devoted to a single digit: which one, which digit, and how many of its 50 loudest pictures show it."""
    best = []
    for u in range(net.a.shape[1]):
        count = np.bincount(y[loudest(net, x, u)], minlength=10)
        best.append((count.max() / 50, u, int(count.argmax())))
    share, unit, digit = max(best)
    return unit, digit, float(share)


def hidden_share(net: Net, x: np.ndarray, y: np.ndarray, unit: int) -> dict[int, float]:
    """For each digit, how much is lost if this unit is switched off?"""
    before, after = net.points(x).argmax(1), net.points(x, [unit]).argmax(1)
    return {d: float((before[y == d] == d).mean() - (after[y == d] == d).mean()) for d in range(10)}


def probe(h: np.ndarray, answer: np.ndarray, new: np.ndarray, truth: np.ndarray, calm: float = 1.0) -> float:
    """Can something be read off the units that nobody asked for? A straight line is fitted, and tried on new pictures."""
    a = np.column_stack([h, np.ones(len(h))])
    w = np.linalg.solve(a.T @ a + calm * np.eye(a.shape[1]), a.T @ (answer * 2.0 - 1))
    return float(((np.column_stack([new, np.ones(len(new))]) @ w > 0) == truth).mean())


def push(net: Net, x: np.ndarray, towards: int, away: int, much: float) -> np.ndarray:
    """Adds a direction to the units, from one digit to another one, and lets the network go on calculating."""
    way = net.b[:, towards] - net.b[:, away]
    return (np.maximum(0, net.units(x) + much * way / np.linalg.norm(way)) @ net.b + net.d).argmax(1)


def draw(dots: np.ndarray) -> list[str]:
    """Eight rows of signs: # for what a unit likes, - for what it does not like."""
    top = np.abs(dots).max()
    return ["".join("#" if v > 0.4 * top else "-" if v < -0.4 * top else "." for v in row) for row in dots.reshape(8, 8)]
