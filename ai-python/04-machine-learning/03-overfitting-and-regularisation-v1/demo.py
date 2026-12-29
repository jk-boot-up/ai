"""Follows a student who learns the answers by heart, and a teacher who makes learning by heart expensive."""

import numpy as np
from curves import best_calm, fit, mistake

CANDIDATES = [0.0, 1e-4, 1e-3, 1e-2, 0.1, 1.0, 10.0]


def day(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """The temperature over a day (time from -1 for morning to 1 for night), measured with a poor thermometer."""
    rng = np.random.default_rng(seed)
    x = np.sort(rng.uniform(-1, 1, n))
    return x, 18 + 6 * np.sin(2.5 * x) + rng.normal(0, 1.2, n)


def main() -> None:
    x, y = day(12, 1)
    x_new, y_new = day(200, 2)
    print("Twelve measurements of one day")
    print("  " + ", ".join(f"{v:.0f}" for v in y) + " degrees")

    print("\nMore and more bends")
    for degree in (1, 3, 6, 9):
        w = fit(x, y, degree)
        print(f"  {degree:>2} bends allowed: wrong by {mistake(w, x, y):.1f} on the known points, by {mistake(w, x_new, y_new):.1f} on new ones")

    print("\nThe wild curve has wild numbers")
    for degree in (3, 9):
        print(f"  {degree:>2} bends: the largest number is {np.abs(fit(x, y, degree)[1:]).max():,.0f}")

    print("\nLarge numbers cost something")
    for calm in CANDIDATES:
        w = fit(x, y, 9, calm)
        print(f"  price {calm:<6g} largest number {np.abs(w[1:]).max():>9,.1f}, known points {mistake(w, x, y):.1f}, new points {mistake(w, x_new, y_new):.1f}")

    print("\nChoosing the price")
    x_check, y_check = day(12, 3)
    chosen = best_calm(x, y, x_check, y_check, 9, CANDIDATES)
    print(f"  twelve other points choose the price {chosen:g}: wrong by {mistake(fit(x, y, 9, chosen), x_new, y_new):.1f} on new points")

    print("\nMore examples help as well")
    for n in (12, 50, 500):
        print(f"  {n:>3} points, 9 bends, no price: wrong by {mistake(fit(*day(n, 1), 9), x_new, y_new):.1f} on new points")


if __name__ == "__main__":
    main()
