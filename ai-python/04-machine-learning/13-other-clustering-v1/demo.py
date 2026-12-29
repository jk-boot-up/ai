"""Follows somebody who looks down on a lake at night and counts the villages by their lights."""

import numpy as np
from islands import ALONE, cut, dbscan, family_tree

CITIES = {"Bern": (7.45, 46.95), "Basel": (7.59, 47.56), "Zurich": (8.54, 47.37), "Lucerne": (8.31, 47.05), "Geneva": (6.14, 46.20), "Lausanne": (6.63, 46.52), "Lugano": (8.95, 46.01)}


def lights(seed: int = 0) -> np.ndarray:
    """A long village along the shore, a round one inside the bend, and a few lonely farms."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, np.pi, 90)
    shore = np.column_stack([4 * np.cos(t), 4 * np.sin(t)]) + rng.normal(0, 0.15, (90, 2))
    harbour = rng.normal(0, 0.45, (50, 2)) + [0, 0.8]
    farms = np.array([[-3.5, 5.0], [3.8, 4.6], [2.0, -1.2], [-2.2, -1.0], [0.2, 5.4]])
    return np.vstack([shore, harbour, farms]).round(2)


def kilometres() -> np.ndarray:
    """Places of the cities on a flat map, in kilometres."""
    return np.array([(lon * 111.3 * np.cos(np.radians(46.8)), lat * 111.3) for lon, lat in CITIES.values()])


def sizes(group: np.ndarray) -> str:
    return f"groups of {np.bincount(group[group >= 0]).tolist()}, alone {np.sum(group == ALONE)}"


def main() -> None:
    X = lights()
    print("Lights at night")
    print(f"  {len(X)} lights: a village along the shore, one at the harbour, and some lonely farms")

    print("\nFollow the crowd")
    group = dbscan(X, 0.7, 4)
    print(f"  reach 0.7, a crowd is 4: {sizes(group)}")
    p = X[10]
    print(f"  the light at ({p[0]:.1f}, {p[1]:.1f}) has {np.sum(((X - p) ** 2).sum(axis=1) <= 0.49)} lights within its reach, itself included")

    print("\nToo short, too far")
    for reach in (0.25, 0.7, 3.0):
        g = dbscan(X, reach, 4)
        print(f"  reach {reach:<4}: {g.max() + 1} groups, {np.sum(g == ALONE)} alone")

    names = list(CITIES)
    tree = family_tree(kilometres())
    print("\nA family tree of cities")
    known = dict(enumerate(names))
    for step, (a, b, way) in enumerate(tree):
        known[len(names) + step] = f"{known[a]} + {known[b]}"
        print(f"  {way:>3.0f} km: {known[a]}  with  {known[b]}")

    print("\nCut the tree")
    for height in (50, 70, 100):
        g = cut(tree, len(names), height)
        print(f"  at {height:>3} km: " + " | ".join(", ".join(n for n, k in zip(names, g, strict=True) if k == i) for i in range(g.max() + 1)))


if __name__ == "__main__":
    main()
