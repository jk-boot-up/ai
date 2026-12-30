"""Who bites whom? Words need a place. By hand: the hands of many clocks, and turning the words themselves."""

import numpy as np

RNG = np.random.default_rng(1)
WORDS = {w: RNG.normal(size=16) for w in ("the", "dog", "bites", "man")}


def clocks(places: int, size: int = 16, slowest: float = 100.0) -> np.ndarray:
    """Every place gets the hands of size / 2 clocks. The first one turns fast, and each further one more slowly."""
    speed = slowest ** (-np.arange(size // 2) / (size // 2))
    angle = np.arange(places)[:, None] * speed
    out = np.empty((places, size))
    out[:, 0::2], out[:, 1::2] = np.sin(angle), np.cos(angle)
    return out


def turn(X: np.ndarray, places: np.ndarray, slowest: float = 100.0) -> np.ndarray:
    """Rotary positions: takes the numbers in pairs, and turns each pair like a hand. The further back in the text, the further it is turned."""
    half = X.shape[1] // 2
    angle = places[:, None] * slowest ** (-np.arange(half) / half)
    a, b = X[:, 0::2], X[:, 1::2]
    out = np.empty_like(X)
    out[:, 0::2], out[:, 1::2] = a * np.cos(angle) - b * np.sin(angle), a * np.sin(angle) + b * np.cos(angle)
    return out


def points(X: np.ndarray, kind: str = "none", start: int = 0) -> np.ndarray:
    """How much each word looks at each other one, with and without places. `start` is where the text begins."""
    places = np.arange(start, start + len(X))
    if kind == "clocks":
        X = X + clocks(start + len(X))[start:]
    if kind == "turned":
        X = turn(X, places)
    return X @ X.T / np.sqrt(X.shape[1])


def meaning(sentence: str, kind: str) -> np.ndarray:
    """What the word bites has seen after one round of looking."""
    words = sentence.split()
    X = np.array([WORDS[w] for w in words])
    p = points(X, kind)
    s = np.exp(p - p.max(axis=1, keepdims=True))
    s /= s.sum(axis=1, keepdims=True)
    seen = X + clocks(len(words)) if kind == "clocks" else X
    return (s @ seen)[words.index("bites")]
