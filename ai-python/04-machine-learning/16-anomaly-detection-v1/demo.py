"""Follows somebody who looks through the payments of a card, and finds one that does not fit."""

import numpy as np
from odd import Isolation, how_odd, usual


def payments(seed: int = 0) -> np.ndarray:
    """200 payments: the hour of the day and the amount. Small ones around noon, larger ones in the evening."""
    rng = np.random.default_rng(seed)
    noon = np.column_stack([rng.normal(12.3, 0.7, 120), rng.normal(12, 3, 120)])
    evening = np.column_stack([rng.normal(18.5, 1.0, 80), rng.normal(60, 12, 80)])
    return np.vstack([noon, evening]).round(1)


def main() -> None:
    lunches = np.array([11.5, 12.0, 9.8, 13.2, 12.4, 10.9, 14.0, 950.0])
    print("Eight payments for lunch")
    print(f"  {', '.join(f'{v:g}' for v in lunches)}")

    print("\nThe crazy one hides itself")
    mean, sd = lunches.mean(), lunches.std()
    print(f"  average {mean:.0f}, standard deviation {sd:.0f}: the 950 is only {(950 - mean) / sd:.1f} deviations away")
    middle, distance = usual(lunches)
    print(f"  median {middle:.1f}, usual distance {distance:.1f}: the 950 is {how_odd(lunches, [950])[0]:.0f} away")

    X = payments()
    print("\nTwo hundred payments")
    print("  small ones around noon, larger ones in the evening")
    new = {"12 at noon": (12.5, 12), "60 in the evening": (18.5, 60), "60 at noon": (12.3, 62), "15 at night": (3.2, 15), "900 at night": (3.0, 900)}
    points = np.array(list(new.values()), dtype=float)

    print("\nEach number by itself")
    hours, amounts = how_odd(X[:, 0], points[:, 0]), how_odd(X[:, 1], points[:, 1])
    for name, h, a in zip(new, hours, amounts, strict=True):
        print(f"  {name:<18} hour {h:>4.1f}, amount {a:>5.1f}: {'odd' if max(h, a) > 3.5 else 'normal'}")

    print("\nHow quickly is it alone")
    marks = Isolation().fit(X).score(points)
    for name, m in zip(new, marks, strict=True):
        print(f"  {name:<18} {m:.2f}{'  odd' if m > 0.6 else ''}")

    print("\nWhere to draw the line")
    known = Isolation(rounds=30).fit(X).score(X)
    for line in (0.5, 0.55, 0.6, 0.65):
        print(f"  above {line:<4}: {np.sum(known > line):>3} of 200 ordinary payments would be stopped")


if __name__ == "__main__":
    main()
