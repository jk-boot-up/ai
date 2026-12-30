"""Reading a whole book at once, by hand: do not look at everything, or at least do not write everything down."""

import numpy as np


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def full(q: np.ndarray, k: np.ndarray, v: np.ndarray) -> tuple[np.ndarray, int]:
    """Everybody looks at everybody before them. Returns the result, and the largest number of shares that lay on the table at once."""
    n = len(q)
    points = np.where(np.tri(n, dtype=bool), q @ k.T, -np.inf)
    return softmax(points) @ v, n * n


def in_portions(q: np.ndarray, k: np.ndarray, v: np.ndarray, portion: int) -> tuple[np.ndarray, int]:
    """Exactly the same result, but the questions are worked off in portions. The table never gets larger than portion · n."""
    out = np.empty_like(v)
    for a in range(0, len(q), portion):
        b = min(a + portion, len(q))
        points = np.where(np.tri(b - a, b, a, dtype=bool), q[a:b] @ k[:b].T, -np.inf)
        out[a:b] = softmax(points) @ v[:b]
    return out, portion * len(q)


def window(q: np.ndarray, k: np.ndarray, v: np.ndarray, back: int, always: int = 0) -> tuple[np.ndarray, int]:
    """Everybody looks only at the last `back` words, and at the first `always` words of the text, which serve as a notice board."""
    out = np.empty_like(v)
    looks = 0
    for i in range(len(q)):
        near = np.arange(max(0, i - back + 1), i + 1)
        who = np.union1d(near, np.arange(min(always, i + 1)))
        out[i] = softmax(q[i] @ k[who].T) @ v[who]
        looks += len(who)
    return out, looks


def looks(n: int) -> int:
    return n * (n + 1) // 2


def reach(floors: int, back: int) -> int:
    """How far back can news travel, if on every floor it is handed on by up to `back` - 1 words?"""
    return floors * (back - 1)


def telegraph(n: int, floors: int, back: int) -> int:
    """Tries it out: puts a message on the first word, and lets it be handed on. Returns the last word that has heard of it."""
    knows = np.zeros(n)
    knows[0] = 1
    for _ in range(floors):
        knows = np.array([knows[max(0, i - back + 1) : i + 1].max() for i in range(n)])
    return int(np.flatnonzero(knows)[-1])


def haystack(n: int, at: int, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """A long text of random words. At place `at` stands a needle, and the last word asks for it. The needle has the content 1, all others 0."""
    r = np.random.default_rng(seed)
    k = r.normal(size=(n, 32)) * 0.7
    q, v = r.normal(size=(n, 32)) * 0.5, np.zeros((n, 1))
    q[-1] = k[at] * 0.9
    v[at] = 1
    return q, k, v
