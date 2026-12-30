"""A reader that needs no looking back, by hand: it keeps only a small note, and changes it with every word."""

import numpy as np


def fading(x: np.ndarray, keep: float) -> np.ndarray:
    """The simplest note: one number. With every word, the old fades a little, and the new comes in."""
    h, out = 0.0, np.empty(len(x))
    for t, v in enumerate(x):
        h = keep * h + (1 - keep) * v
        out[t] = h
    return out


def all_at_once(x: np.ndarray, keep: float) -> np.ndarray:
    """The same, but for all words at the same time: every word leaves an echo that gets weaker, and all are added up (with the fast Fourier transform)."""
    n = len(x)
    echo = (1 - keep) * keep ** np.arange(n)
    return np.fft.irfft(np.fft.rfft(x, 2 * n) * np.fft.rfft(echo, 2 * n), 2 * n)[:n]


def clever_table(size: int) -> tuple[np.ndarray, np.ndarray]:
    """The table of the HiPPO method. With it, the note always describes the whole past as well as `size` numbers can: as a sum of ever finer waves."""
    n = np.arange(size)
    A = -np.where(n[:, None] > n, np.sqrt((2 * n[:, None] + 1) * (2 * n + 1)), 0.0) - np.diag(n + 1.0)
    return A, np.sqrt(2 * n + 1.0)


def take_notes(x: np.ndarray, size: int) -> np.ndarray:
    """Reads the words one after the other. The note always has the same size, however long the text is. O(size²) for each word."""
    A, b = clever_table(size)
    h, one = np.zeros(size), np.eye(size)
    for t, v in enumerate(x, start=1):
        h = np.linalg.solve(one - A / (2 * t), (one + A / (2 * t)) @ h + b * v / t)
    return h


def read_back(h: np.ndarray, places: np.ndarray) -> np.ndarray:
    """Turns the note back into the past: what was at these places (0 is the beginning, 1 is now)?"""
    z = 2 * places - 1
    waves = np.polynomial.legendre.legvander(z, len(h) - 1) * np.sqrt(2 * np.arange(len(h)) + 1)
    return waves @ h


def melody(n: int) -> np.ndarray:
    """A smooth curve that goes up and down."""
    t = np.linspace(0, 1, n)
    return np.sin(5 * t * np.pi) + 0.6 * np.sin(11 * t * np.pi + 1) + 0.5 * t


def work(n: int, d: int, note: int) -> tuple[int, int]:
    """The number of multiplications for the next word: looking back at n words, or only updating the note."""
    return n * d, note * note
