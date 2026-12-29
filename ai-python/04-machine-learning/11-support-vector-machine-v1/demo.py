"""Follows a road builder who has to lay a street between two villages that do not like each other."""

import numpy as np
from street import Street, lift


def villages(n: int, seed: int, apart: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    """Houses in the west (-1) and in the east (+1)."""
    rng = np.random.default_rng(seed)
    y = np.repeat([-1, 1], n // 2)
    return (rng.normal(0, 0.7, (n, 2)) + np.outer(y, [apart / 2, apart / 3])).round(1), y


def ring(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """A village (-1) with farms all around it (+1)."""
    rng = np.random.default_rng(seed)
    y = np.repeat([-1, 1], n // 2)
    radius = np.where(y < 0, rng.uniform(0, 1, n), rng.uniform(1.7, 2.6, n))
    angle = rng.uniform(0, 2 * np.pi, n)
    return np.column_stack([radius * np.cos(angle), radius * np.sin(angle)]), y


def main() -> None:
    X, y = villages(40, 3)
    print("Two villages")
    print(f"  {np.sum(y < 0)} houses in the west, {np.sum(y > 0)} in the east")

    print("\nMany lines would do")
    for name, w, b in (("steep", [1.0, 0.3], 0.0), ("slanted", [1.0, 1.0], 0.0), ("flat", [0.7, 1.0], 0.0)):
        w = np.array(w) / np.linalg.norm(w)
        gap = (y * (X @ w + b)).min()
        print(f"  a {name:<7} line: {'all right' if gap > 0 else 'some houses are on the wrong side'}, nearest house {gap:.2f} away")

    street = Street(strict=100).fit(X, y)
    edge = street.at_the_edge(X, y)
    print("\nThe widest street")
    print(f"  width {street.width:.2f}, so the nearest house is {street.width / 2:.2f} away; right for {np.mean(np.sign(street.side(X)) == y):.0%} of the houses")

    print("\nOnly a few houses decide")
    print(f"  {len(edge)} of {len(X)} houses stand at the edge")
    again = Street(strict=100 * len(edge) / len(X)).fit(X[edge], y[edge])
    print(f"  all other houses are torn down: width {again.width:.2f}")

    print("\nOne house too close")
    X2, y2 = np.vstack([X, [[-0.2, 0.3]]]), np.append(y, -1)
    for strict in (1000, 100):
        s = Street(strict).fit(X2, y2)
        print(f"  strict {strict:>4}: width {s.width:.2f}, houses on the street {np.sum(y2 * s.side(X2) < 0.95)}")

    print("\nA village inside a ring")
    R, z = ring(100, 1)
    flat, high = Street(100).fit(R, z), Street(100).fit(lift(R), z)
    print(f"  with a straight street: {np.mean(np.sign(flat.side(R)) == z):.0%} right")
    print(f"  after lifting the farms up: {np.mean(np.sign(high.side(lift(R))) == z):.0%} right")


if __name__ == "__main__":
    main()
