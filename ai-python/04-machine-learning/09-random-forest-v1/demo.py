"""Follows somebody who has to decide whether to buy a used car, and asks a crowd of advisers."""

from math import comb

import numpy as np
from forest import Forest, right

COLUMNS = ["age", "kilometres", "owners", "rust"]


def cars(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Used cars, and whether they lasted for two more years. Old age, many kilometres and rust work together; there is also luck."""
    rng = np.random.default_rng(seed)
    X = np.column_stack([rng.uniform(1, 15, n), rng.uniform(10, 250, n), rng.integers(1, 6, n), rng.uniform(0, 10, n)]).round(1)
    trouble = X[:, 0] / 15 + X[:, 1] / 250 + X[:, 3] / 10 + 0.1 * X[:, 2] + rng.normal(0, 0.22, n)
    return X, trouble < 1.75


def crowd(size: int, single: float) -> float:
    """How often the majority is right, if each member is right with the chance `single`, independently of the others."""
    return sum(comb(size, k) * single**k * (1 - single) ** (size - k) for k in range(size // 2 + 1, size + 1))


def main() -> None:
    X, y = cars(300, 1)
    X_new, y_new = cars(1000, 2)
    print("The wisdom of a crowd")
    for size in (1, 11, 101):
        print(f"  {size:>3} advisers, each right in 65%: the majority is right in {crowd(size, 0.65):.0%}")

    print("\nFriends who have read the same newspaper")
    one = Forest(1, columns=4, seed=0).fit(X, y)
    print(f"  one full tree: {right(one.predict(X_new), y_new):.0%} right on new cars")
    drawn = np.random.default_rng(0).integers(0, 300, 300)
    print(f"  each tree draws 300 of 300 cars with putting back, and so sees {len(set(drawn.tolist())) / 300:.0%} of them")

    print("\nAsking more and more trees")
    forest = Forest(100, columns=2, seed=1).fit(X, y)
    singles = [right(t.chance(X_new) > 0.5, y_new) for t in forest.trees]
    print(f"  the single trees: between {min(singles):.0%} and {max(singles):.0%}, on average {np.mean(singles):.0%}")
    for size in (5, 25, 100):
        said = np.mean([t.chance(X_new) > 0.5 for t in forest.trees[:size]], axis=0) > 0.5
        print(f"  {size:>3} trees together: {right(said, y_new):.0%}")

    print("\nOne car")
    car = np.array([[7.0, 140.0, 2.0, 5.0]])
    print(f"  7 years, 140 thousand kilometres, 2 owners, some rust: {forest.votes(car)[0]:.0%} of the trees say buy")

    print("\nAn exam for free")
    known = ~np.isnan(forest.votes_outside)
    print(f"  each car is judged by the trees that have not seen it: {right(forest.votes_outside[known] > 0.5, y[known]):.0%}")

    print("\nWhat matters")
    rng = np.random.default_rng(0)
    base = right(forest.predict(X_new), y_new)
    for i, name in enumerate(COLUMNS):
        mixed = X_new.copy()
        mixed[:, i] = rng.permutation(mixed[:, i])
        print(f"  {name:<11} mixed up: {(base - right(forest.predict(mixed), y_new)) * 100:>4.1f} points worse")


if __name__ == "__main__":
    main()
