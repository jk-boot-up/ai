"""Follows points that get lost in the fog, and finds the way back."""

import numpy as np
from fog import clear_up, distance, drawing, fog, guess, levels, spiral


def main() -> None:
    x, r = spiral(), np.random.default_rng(1)
    print("A pattern")
    for row in drawing(x):
        print(f"  {row}".rstrip())

    print("\nInto the fog")
    for much in (0.05, 0.3, 3.0):
        print(f"  fog of {much:<4}: the points are {distance(fog(x, much, r), x):.2f} away from the pattern")

    print("\nWhere did it come from")
    p = np.array([[0.6, 0.6]])
    for much in (3.0, 0.5, 0.1):
        print(f"  a point at 0.60, 0.60 in a fog of {much}: probably from {guess(p, much, x)[0].round(2).tolist()}")

    print("\nIn one go, or little by little")
    start = 3.0 * np.random.default_rng(2).normal(size=(300, 2))
    print(f"  fog levels for 8 steps: {levels(8).round(2).tolist()}")
    for steps in (1, 3, 8, 40):
        end = clear_up(start, x, steps)[-1]
        used = len({int(i) for i in ((end[:, None] - x[None]) ** 2).sum(2).argmin(1)})
        print(f"  {steps:>2} step{'s' if steps > 1 else ' '}: {distance(end, x):.3f} away from the pattern, spread over {used} of 200 places")

    print("\nOut of the fog")
    way = clear_up(start, x, 40)
    for k in (0, 20, 30, 40):
        print(f"  after {k:>2} steps: {distance(way[k], x):.2f} away")
    for row in drawing(way[-1]):
        print(f"  {row}".rstrip())

    print("\nToo perfect")
    print(f"  {np.mean(np.sqrt(((way[-1][:, None] - x[None]) ** 2).sum(2)).min(1) < 0.001):.0%} of the new points lie exactly on a known one")


if __name__ == "__main__":
    main()
