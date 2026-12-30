"""Squeezes digits through a narrow door, by hand: 64 numbers become a few, and then 64 again."""

import numpy as np
from sklearn.datasets import load_digits


def digits() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """1,797 handwritten digits with 8 by 8 points, already on this computer. Returns pictures and names for training, and then for the test."""
    x, y = load_digits(return_X_y=True)
    order = np.random.default_rng(0).permutation(len(x))
    x, y = x[order] / 16, y[order]
    return x[:1400], y[:1400], x[1400:], y[1400:]


class Squeezer:
    """64 -> 48 -> door -> 48 -> 64. The first half packs, and the second half unpacks."""

    def __init__(self, door: int, inner: int = 48, seed: int = 0) -> None:
        r, sizes = np.random.default_rng(seed), [64, inner, door, inner, 64]
        self.W = [r.normal(0, np.sqrt(1 / a), (a, b)) for a, b in zip(sizes, sizes[1:], strict=False)]
        self.b = [np.zeros(b) for b in sizes[1:]]

    def layers(self, x: np.ndarray) -> list[np.ndarray]:
        """What comes out after each of the four layers. The door and the last one are left as they are, the others get a soft bend."""
        out = [x]
        for i, (W, b) in enumerate(zip(self.W, self.b, strict=True)):
            z = out[-1] @ W + b
            out.append(np.tanh(z) if i in (0, 2) else z)
        return out

    def pack(self, x: np.ndarray) -> np.ndarray:
        return self.layers(x)[2]

    def unpack(self, code: np.ndarray) -> np.ndarray:
        return np.tanh(code @ self.W[2] + self.b[2]) @ self.W[3] + self.b[3]

    def both(self, x: np.ndarray) -> np.ndarray:
        return self.layers(x)[-1]

    def slopes(self, x: np.ndarray) -> tuple[float, list[np.ndarray]]:
        """The goal is the picture itself. How far off is it, and how must each weight change?"""
        out = self.layers(x)
        off = out[-1] - x
        d, gW, gb = 2 * off / off.size, [], []
        for i in reversed(range(4)):
            if i in (0, 2):
                d = d * (1 - out[i + 1] ** 2)
            gW.append(out[i].T @ d)
            gb.append(d.sum(0))
            d = d @ self.W[i].T
        return float((off**2).mean()), gW[::-1] + gb[::-1]


def learn(s: Squeezer, x: np.ndarray, rounds: int = 60, rate: float = 0.003, seed: int = 0) -> list[float]:
    r, p, history = np.random.default_rng(seed), s.W + s.b, []
    fast, slow, n = [np.zeros_like(a) for a in p], [np.zeros_like(a) for a in p], 0
    for _ in range(rounds):
        losses = []
        for part in np.array_split(r.permutation(len(x)), len(x) // 50):
            loss, g = s.slopes(x[part])
            n += 1
            for a, m, v, d in zip(p, fast, slow, g, strict=True):
                m += 0.1 * (d - m)
                v += 0.001 * (d * d - v)
                a -= rate * (m / (1 - 0.9**n)) / (np.sqrt(v / (1 - 0.999**n)) + 1e-8)
            losses.append(loss)
        history.append(float(np.mean(losses)))
    return history


def off(s: Squeezer, x: np.ndarray) -> np.ndarray:
    """How far each picture is off after going through the door: the average error of a point, 0 to 1."""
    return np.sqrt(((s.both(x) - x) ** 2).mean(axis=1))


def drawn(x: np.ndarray) -> list[str]:
    return ["".join(" .:oO#"[int(np.clip(v, 0, 0.999) * 6)] * 2 for v in row) for row in x.reshape(8, 8)]


def side_by_side(*pictures: np.ndarray) -> str:
    return "\n".join(("  " + "   ".join(rows)).rstrip() for rows in zip(*map(drawn, pictures), strict=True))
