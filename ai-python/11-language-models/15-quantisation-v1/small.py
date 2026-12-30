"""The same model in a quarter of the memory, by hand: exact numbers become a few steps on a ladder."""

import numpy as np
from sklearn.datasets import load_digits


def ladder(w: np.ndarray, bits: int, each_row: bool = True) -> tuple[np.ndarray, np.ndarray]:
    """Rounds each number to the nearest rung. With 8 bits, the rungs are -127 to 127. Returns the rungs, and how far apart they are."""
    top = 2 ** (bits - 1) - 1
    largest = np.abs(w).max(axis=1, keepdims=True) if each_row else np.abs(w).max().reshape(1, 1)
    step = np.maximum(largest, 1e-12) / top
    return np.clip(np.round(w / step), -top, top).astype(np.int8), step


def back(rungs: np.ndarray, step: np.ndarray) -> np.ndarray:
    return rungs * step


def pack(rungs: np.ndarray) -> np.ndarray:
    """Two numbers with 4 bits each fit into one byte."""
    flat = (rungs.ravel() + 8).astype(np.uint8)
    flat = np.append(flat, np.uint8(0)) if len(flat) % 2 else flat
    return flat[::2] << 4 | flat[1::2]


def unpack(packed: np.ndarray, shape: tuple[int, ...]) -> np.ndarray:
    both = np.stack([packed >> 4, packed & 15], 1).ravel().astype(np.int8) - 8
    return both[: int(np.prod(shape))].reshape(shape)


def multiply(x: np.ndarray, rungs: np.ndarray, step: np.ndarray) -> np.ndarray:
    """x @ w, but calculated with whole numbers only. Only at the very end, the size of the steps is taken into account.
    `rungs` belongs to the table lying on its side: each row is one of the results."""
    xi, xs = ladder(x, 8)
    return (xi.astype(np.int32) @ rungs.T.astype(np.int32)) * xs * step.T


class Reader:
    """A network for handwritten digits: 64 -> 128 -> 10, already trained."""

    def __init__(self, seed: int = 0) -> None:
        d = load_digits()
        r = np.random.default_rng(seed)
        order = r.permutation(len(d.data))
        x, y = d.data[order] / 16, d.target[order]
        self.exam = x[1300:], y[1300:]
        self.U, self.V = r.normal(0, 0.12, (64, 128)), r.normal(0, 0.09, (128, 10))
        for n in range(1200):
            i = r.integers(0, 1300, 64)
            h = np.maximum(0, x[i] @ self.U)
            z = h @ self.V
            p = np.exp(z - z.max(1, keepdims=True))
            d_ = (p / p.sum(1, keepdims=True) - np.eye(10)[y[i]]) / 64
            self.U, self.V = self.U - 0.5 * (1 - n / 1300) * x[i].T @ (d_ @ self.V.T * (h > 0)), self.V - 0.5 * (1 - n / 1300) * h.T @ d_

    def right(self, U: np.ndarray | None = None, V: np.ndarray | None = None) -> float:
        x, y = self.exam
        said = (np.maximum(0, x @ (self.U if U is None else U)) @ (self.V if V is None else V)).argmax(1)
        return float((said == y).mean())

    def coarse(self, bits: int, each_row: bool = True) -> float:
        """The mark in the exam, if both tables have only so many bits."""
        return self.right(back(*ladder(self.U.T, bits, each_row)).T, back(*ladder(self.V.T, bits, each_row)).T)

    def whole_numbers(self) -> float:
        x, y = self.exam
        h = np.maximum(0, multiply(x, *ladder(self.U.T, 8)))
        return float((multiply(h, *ladder(self.V.T, 8)).argmax(1) == y).mean())


def memory(numbers: int, bits: int) -> int:
    """In bytes."""
    return numbers * bits // 8
