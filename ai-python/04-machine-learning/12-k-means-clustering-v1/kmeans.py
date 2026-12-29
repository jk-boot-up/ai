"""k-means: put every point to its nearest centre, move each centre into the middle of its points, and repeat."""

import numpy as np


def nearest(X: np.ndarray, centres: np.ndarray) -> np.ndarray:
    """The number of the nearest centre for each point. O(points * centres)."""
    return ((X[:, None, :] - centres[None]) ** 2).sum(axis=2).argmin(axis=1)


def middles(X: np.ndarray, group: np.ndarray, centres: np.ndarray) -> np.ndarray:
    """Moves each centre into the middle of its points. A centre without points stays where it is."""
    return np.array([X[group == k].mean(axis=0) if np.any(group == k) else c for k, c in enumerate(centres)])


def walk(X: np.ndarray, group: np.ndarray, centres: np.ndarray) -> float:
    """The sum of the squared ways from all points to their centres. This is what k-means makes small."""
    return float(((X - centres[group]) ** 2).sum())


def history(X: np.ndarray, start: np.ndarray, most: int = 100) -> list[tuple[np.ndarray, np.ndarray]]:
    """All rounds until nothing changes any more: the centres and the groups of each round."""
    centres = np.asarray(start, dtype=float)
    rounds = [(centres, nearest(X, centres))]
    for _ in range(most):
        moved = middles(X, rounds[-1][1], rounds[-1][0])
        group = nearest(X, moved)
        done = np.allclose(moved, rounds[-1][0])
        if done:
            break
        rounds.append((moved, group))
    return rounds


def spread_start(X: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    """k-means++: the first centre is any point, and each further one is most likely far away from all that are there already."""
    centres = [X[rng.integers(len(X))]]
    while len(centres) < k:
        far = ((X[:, None] - np.array(centres)[None]) ** 2).sum(axis=2).min(axis=1)
        centres.append(X[rng.choice(len(X), p=far / far.sum())])
    return np.array(centres)


def kmeans(X: np.ndarray, k: int, seed: int = 0, tries: int = 10) -> tuple[np.ndarray, np.ndarray, float]:
    """The best of several tries, each from another start: centres, groups and the sum of all squared ways."""
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(tries):
        centres, group = history(X, spread_start(X, k, rng))[-1]
        total = walk(X, group, centres)
        if best is None or total < best[2]:
            best = centres, group, total
    return best
