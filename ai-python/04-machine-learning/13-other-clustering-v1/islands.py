"""Clustering without a given number of groups: DBSCAN follows crowds, and a family tree joins the nearest groups step by step."""

from collections import deque

import numpy as np

ALONE = -1


def dbscan(X: np.ndarray, reach: float, crowd: int) -> np.ndarray:
    """Whoever has at least `crowd` points (itself included) within reach is in a crowd. Crowds that touch are one group. Whoever is near none is alone.

    O(n²) here; with a k-d tree O(n log n) on a map.
    """
    near = [np.flatnonzero(((X - p) ** 2).sum(axis=1) <= reach**2) for p in X]
    group = np.full(len(X), ALONE)
    found = 0
    for start in range(len(X)):
        if group[start] != ALONE or len(near[start]) < crowd:
            continue
        group[start] = found
        waiting = deque([start])
        while waiting:
            for other in near[waiting.popleft()]:
                if group[other] == ALONE:
                    group[other] = found
                    if len(near[other]) >= crowd:
                        waiting.append(other)
        found += 1
    return group


def family_tree(X: np.ndarray) -> list[tuple[int, int, float]]:
    """Joins the two nearest groups, again and again, until only one is left. The way between two groups is that of their nearest points.

    New groups get the numbers n, n+1, ... O(n³) in this simple form.
    """
    ways = np.sqrt(((X[:, None] - X[None]) ** 2).sum(axis=2))
    np.fill_diagonal(ways, np.inf)
    name = list(range(len(X)))
    joined = []
    for step in range(len(X) - 1):
        a, b = sorted(divmod(int(ways.argmin()), len(X)))
        joined.append((*sorted((name[a], name[b])), float(ways[a, b])))
        ways[a] = np.minimum(ways[a], ways[b])
        ways[:, a] = ways[a]
        ways[a, a] = np.inf
        ways[b], ways[:, b] = np.inf, np.inf
        name[a] = len(X) + step
    return joined


def cut(joined: list[tuple[int, int, float]], n: int, height: float) -> np.ndarray:
    """Cuts the family tree at a height: all joins above it are undone."""
    members = {i: [i] for i in range(n)}
    for step, (a, b, way) in enumerate(joined):
        if way <= height:
            members[n + step] = members.pop(a) + members.pop(b)
    group = np.empty(n, dtype=int)
    for k, m in enumerate(sorted(members.values(), key=min)):
        group[m] = k
    return group
