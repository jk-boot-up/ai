"""A small add-on instead of a new model, by hand: the large table stays as it is, and two narrow ones are added."""

import numpy as np


def rows(n: int, seed: int) -> np.ndarray:
    return np.random.default_rng(seed).normal(size=(n, 40))


class Net:
    """40 -> 60 -> 10, with a bend in between. Each of the two tables may get an add-on: A (narrow) times B (narrow)."""

    def __init__(self, seed: int = 0) -> None:
        r = np.random.default_rng(seed)
        self.W = [r.normal(0, 40**-0.5, (40, 60)), r.normal(0, 60**-0.5, (60, 10))]
        self.addon: list[tuple[np.ndarray, np.ndarray]] | None = None

    def tables(self) -> list[np.ndarray]:
        return self.W if self.addon is None else [W + A @ B for W, (A, B) in zip(self.W, self.addon, strict=True)]

    def forward(self, x: np.ndarray) -> np.ndarray:
        U, V = self.tables()
        return np.tanh(x @ U) @ V

    def attach(self, rank: int, seed: int = 0) -> None:
        """B begins with zeros. So at first, the add-on changes nothing at all."""
        r = np.random.default_rng(seed)
        self.addon = [(r.normal(0, W.shape[0] ** -0.5, (W.shape[0], rank)), np.zeros((rank, W.shape[1]))) for W in self.W]

    def melt(self) -> None:
        """Adds the add-on to the large tables for good. After that, it costs no extra time."""
        self.W, self.addon = self.tables(), None

    def slopes(self, x: np.ndarray, y: np.ndarray) -> tuple[float, list[np.ndarray]]:
        """How would the large tables have to change?"""
        U, V = self.tables()
        h = np.tanh(x @ U)
        off = h @ V - y
        d = 2 * off / off.size
        return float((off**2).mean()), [x.T @ (d @ V.T * (1 - h**2)), h.T @ d]


def learn(net: Net, x: np.ndarray, y: np.ndarray, rounds: int = 150, rate: float = 0.01, seed: int = 0) -> list[float]:
    """Without an add-on, the large tables learn. With one, they are frozen, and only A and B learn: the blame is handed on to them."""
    p = net.W if net.addon is None else [t for pair in net.addon for t in pair]
    r, fast, slow, n, history = np.random.default_rng(seed), [np.zeros_like(a) for a in p], [np.zeros_like(a) for a in p], 0, []
    for _ in range(rounds):
        for part in np.array_split(r.permutation(len(x)), max(len(x) // 32, 1)):
            loss, g = net.slopes(x[part], y[part])
            if net.addon is not None:
                g = [s for G, (A, B) in zip(g, net.addon, strict=True) for s in (G @ B.T, A.T @ G)]
            n += 1
            for a, m, v, d in zip(p, fast, slow, g, strict=True):
                m += 0.1 * (d - m)
                v += 0.001 * (d * d - v)
                a -= rate * (m / (1 - 0.9**n)) / (np.sqrt(v / (1 - 0.999**n)) + 1e-8)
        history.append(loss)
    return history


def changed_teacher(teacher: Net, rank: int, much: float = 0.5, seed: int = 3) -> Net:
    """A new task that is related to the old one: the same tables, plus a change in only a few directions."""
    r, new = np.random.default_rng(seed), Net()
    new.W = [W + much * r.normal(0, W.shape[0] ** -0.5, (W.shape[0], rank)) @ r.normal(0, rank**-0.5, (rank, W.shape[1])) for W in teacher.W]
    return new


def error(net: Net, teacher: Net, seed: int = 99) -> float:
    x = rows(1000, seed)
    return float(((net.forward(x) - teacher.forward(x)) ** 2).mean())
