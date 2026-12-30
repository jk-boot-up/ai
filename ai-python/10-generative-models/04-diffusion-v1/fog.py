"""Takes noise away, a little at a time. By hand, with points on a sheet of paper, and without any network."""

import numpy as np


def spiral(n: int = 200, seed: int = 0) -> np.ndarray:
    """The pattern that is to come out of the fog: points on a spiral."""
    r = np.random.default_rng(seed)
    t = np.sqrt(r.uniform(0.05, 1, n)) * 3 * np.pi
    return np.stack([t * np.cos(t), t * np.sin(t)], 1) / 6 + r.normal(0, 0.03, (n, 2))


def fog(x: np.ndarray, much: float, r: np.random.Generator) -> np.ndarray:
    """Pushes every point somewhere by chance. `much` is how far on average."""
    return x + much * r.normal(size=x.shape)


def guess(z: np.ndarray, much: float, known: np.ndarray) -> np.ndarray:
    """Where did a foggy point probably come from? The average of all known points; those from which it could easily have come count most.
    This is the best possible answer. A network has to learn it, but here we can calculate it."""
    d = ((z[:, None] - known[None]) ** 2).sum(2) / (2 * much**2)
    w = np.exp(-(d - d.min(1, keepdims=True)))
    return w @ known / w.sum(1, keepdims=True)


def levels(steps: int, most: float = 3.0, least: float = 0.004) -> np.ndarray:
    """From thick fog to a clear view: each level is thinner than the last by the same factor, and at the end there is none."""
    return np.append(np.geomspace(most, least, steps), 0.0)


def clear_up(z: np.ndarray, known: np.ndarray, steps: int, r: np.random.Generator | None = None) -> list[np.ndarray]:
    """Begins with pure fog. Each time: guess where it came from, and go only a part of the way there, until the fog is as thin as the next level.
    With `r`, a little new fog is added at each step, and taken away again."""
    much, way = levels(steps), [z]
    for a, b in zip(much, much[1:], strict=False):
        home = guess(z, a, known)
        if r is None or b == 0:
            z = home + b / a * (z - home)
        else:
            fresh = b * np.sqrt(1 - (b / a) ** 2)
            z = home + np.sqrt(b**2 - fresh**2) / a * (z - home) + fresh * r.normal(size=z.shape)
        way.append(z)
    return way


def distance(a: np.ndarray, b: np.ndarray) -> float:
    """How far points are from the pattern on average: the distance to the nearest known point."""
    return float(np.sqrt(((a[:, None] - b[None]) ** 2).sum(2)).min(1).mean())


def drawing(x: np.ndarray, size: int = 21, reach: float = 1.8) -> list[str]:
    paper = [[" "] * (2 * size) for _ in range(size)]
    for a, b in x:
        c, r = int((a + reach) / (2 * reach) * 2 * size), int((reach - b) / (2 * reach) * size)
        if 0 <= r < size and 0 <= c < 2 * size:
            paper[r][c] = "o"
    return [line for row in paper if (line := "".join(row).rstrip())]
