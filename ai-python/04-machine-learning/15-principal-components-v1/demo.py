"""Follows a teapot under a lamp, and pupils whose five marks say almost the same."""

import numpy as np
from shadow import Shadow, spread_along

SUBJECTS = ["algebra", "geometry", "physics", "poetry", "history"]


def leaves(seed: int = 0) -> np.ndarray:
    """Sixty leaves: long ones are usually wide as well. Length and width in centimetres."""
    rng = np.random.default_rng(seed)
    size = rng.normal(0, 1, 60)
    return np.column_stack([8 + 2.4 * size + rng.normal(0, 0.4, 60), 4 + 1.2 * size + rng.normal(0, 0.4, 60)]).round(1)


def marks(seed: int = 0) -> np.ndarray:
    """Marks of 200 pupils from 0 to 100. Behind the five subjects there are two gifts: one for numbers, one for words."""
    rng = np.random.default_rng(seed)
    general, side = rng.normal(0, 10, 200), rng.normal(0, 8, 200)
    noise = rng.normal(0, 4, (200, 5))
    return (60 + general[:, None] + side[:, None] * np.array([1, 0.9, 0.8, -1, -0.9]) + noise).round().clip(0, 100)


def main() -> None:
    X = leaves()
    print("Leaves in two numbers")
    print(f"  {len(X)} leaves, such as {X[0, 0]} cm long and {X[0, 1]} cm wide")

    print("\nTurn the lamp")
    for name, d in (("only the length", (1, 0)), ("only the width", (0, 1)), ("half and half", (1, 1)), ("across", (1, -2))):
        print(f"  {name:<16} spread {spread_along(X, d):.2f}")
    one = Shadow(1).fit(X)
    a, b = one.directions[0]
    print(f"  the best one     spread {one.spread[0]:.2f}, direction {a:.2f} length and {b:.2f} width")

    print("\nOne number in place of two")
    flat = one.flatten(X)
    print(f"  the first leaf becomes {flat[0, 0]:+.2f}, and back again {one.rebuild(flat)[0, 0]:.1f} by {one.rebuild(flat)[0, 1]:.1f} cm")
    print(f"  this one number holds {one.share[0]:.1%} of the differences")

    M = marks()
    s = Shadow(5).fit(M)
    print("\nFive marks")
    for i in range(5):
        print(f"  direction {'ABCDE'[i]}: {s.share[i]:>5.1%}, together {s.share[: i + 1].sum():.1%}")

    print("\nWhat the directions mean")
    for name, d in (("A", s.directions[0]), ("B", s.directions[1])):
        print(f"  {name}: " + ", ".join(f"{subject} {v:+.2f}" for subject, v in zip(SUBJECTS, d, strict=True)))

    two = Shadow(2).fit(M)
    back = two.rebuild(two.flatten(M))
    print("\nBack from two numbers to five marks")
    print(f"  a pupil: {M[0].astype(int).tolist()} becomes {np.round(back[0]).astype(int).tolist()}")
    print(f"  on average {np.abs(back - M).mean():.1f} points wrong")


if __name__ == "__main__":
    main()
