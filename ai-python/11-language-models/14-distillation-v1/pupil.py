"""A big teacher and a small pupil, by hand: the pupil does not learn right and wrong, but how sure the teacher is."""

import numpy as np
from sklearn.datasets import load_digits


def pictures() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Handwritten digits: pictures and answers for learning, and for the exam."""
    d = load_digits()
    order = np.random.default_rng(0).permutation(len(d.data))
    x, y = d.data[order] / 16, d.target[order]
    return x[:1300], y[:1300], x[1300:], y[1300:]


def softmax(z: np.ndarray, warmth: float = 1.0) -> np.ndarray:
    """The warmer, the more evenly the shares are spread, and the better you can see the small ones."""
    e = np.exp((z - z.max(1, keepdims=True)) / warmth)
    return e / e.sum(1, keepdims=True)


class Net:
    """64 dots -> some neurons -> 10 digits."""

    def __init__(self, neurons: int, seed: int = 0) -> None:
        r = np.random.default_rng(seed)
        self.p = [r.normal(0, 1 / 8, (64, neurons)), np.zeros(neurons), r.normal(0, neurons**-0.5, (neurons, 10)), np.zeros(10)]

    def forward(self, x: np.ndarray) -> np.ndarray:
        U, a, V, b = self.p
        self.h = np.maximum(0, x @ U + a)
        return self.h @ V + b

    def size(self) -> int:
        return sum(a.size for a in self.p)


def slopes(net: Net, x: np.ndarray, want: np.ndarray, warmth: float) -> tuple[float, list[np.ndarray]]:
    """`want` are shares for all ten digits: 100% for one of them (hard), or what the teacher thinks (soft)."""
    p = softmax(net.forward(x), warmth)
    d = (p - want) / warmth / len(x) * warmth**2                 # the last factor makes up for the weaker slopes of warm shares
    back = d @ net.p[2].T * (net.h > 0)
    return float(-(want * np.log(p + 1e-12)).sum(1).mean()), [x.T @ back, back.sum(0), net.h.T @ d, d.sum(0)]


def learn(net: Net, x: np.ndarray, want: np.ndarray, warmth: float = 1.0, steps: int = 1500, rate: float = 0.003, seed: int = 0) -> Net:
    r = np.random.default_rng(seed)
    fast, slow = [np.zeros_like(a) for a in net.p], [np.zeros_like(a) for a in net.p]
    for n in range(1, steps + 1):
        i = r.integers(0, len(x), 32)
        for a, m, v, g in zip(net.p, fast, slow, slopes(net, x[i], want[i], warmth)[1], strict=True):
            m += 0.1 * (g - m)
            v += 0.001 * (g * g - v)
            a -= rate * (m / (1 - 0.9**n)) / (np.sqrt(v / (1 - 0.999**n)) + 1e-8)
    return net


def hard(y: np.ndarray) -> np.ndarray:
    return np.eye(10)[y]


def right(net: Net, x: np.ndarray, y: np.ndarray) -> float:
    return float((net.forward(x).argmax(1) == y).mean())
