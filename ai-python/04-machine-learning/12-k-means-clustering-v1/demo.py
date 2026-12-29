"""Follows a baker who wants to place three stalls in a town, so that nobody has to walk far."""

import numpy as np
from kmeans import history, kmeans, nearest, walk

TRUE = np.array([[2.0, 2.0], [7.5, 3.0], [4.5, 7.5]])
UNLUCKY = np.array([[7.2, 2.2], [8.0, 4.0], [3.5, 4.5]])


def town(seed: int = 1) -> np.ndarray:
    """Sixty houses in three quarters, in hundreds of metres."""
    rng = np.random.default_rng(seed)
    return np.vstack([c + rng.normal(0, 0.8, (20, 2)) for c in TRUE]).round(1)


def place(p: np.ndarray) -> str:
    return f"({p[0]:.1f}, {p[1]:.1f})"


def main() -> None:
    X = town()
    start = X[[0, 1, 2]]
    print("Sixty houses, three stalls")
    print("  the stalls begin at three houses next to each other: " + ", ".join(map(place, start)))

    rounds = history(X, start)
    print("\nRound by round")
    for i, (centres, group) in enumerate(rounds):
        print(f"  {'at the start' if i == 0 else f'round {i}':<12} stalls at {', '.join(map(place, centres))}; houses {np.bincount(group, minlength=3).tolist()}; total {walk(X, group, centres):.0f}")

    print("\nAn unlucky start")
    centres, group = history(X, UNLUCKY)[-1]
    print(f"  stalls at {', '.join(map(place, centres))}; houses {np.bincount(group).tolist()}; total {walk(X, group, centres):.0f}")
    print(f"  the best of ten tries: total {kmeans(X, 3)[2]:.0f}")

    print("\nHow many stalls")
    for k in range(1, 7):
        print(f"  {k} {'stall ' if k == 1 else 'stalls'}: total {kmeans(X, k)[2]:.0f}")

    print("\nA new house")
    best = kmeans(X, 3)[0]
    house = np.array([[6.0, 5.0]])
    print(f"  the house at {place(house[0])} goes to the stall at {place(best[nearest(house, best)[0]])}")


if __name__ == "__main__":
    main()
