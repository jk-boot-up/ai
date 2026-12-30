"""Follows four guests in a new town who look for the best of three cafes."""

import numpy as np
from cafes import CAFES, GUESTS, year


def main() -> None:
    print("Three cafes")
    print("  nobody knows it, but a visit is good with " + ", ".join(f"{c:.0%} at {n}" for n, c in CAFES.items()))

    print("\nThe loyal guest")
    stuck = [year(GUESTS["loyal"], 365, s)[0].visits.argmax() for s in range(200)]
    print("  after a year, 200 loyal guests have settled at: " + ", ".join(f"{n} {stuck.count(i)}" for i, n in enumerate(CAFES)))

    print("\nFour guests and one year each")
    for name, kind in GUESTS.items():
        runs = [year(kind, 365, s) for s in range(200)]
        visits = np.mean([g.visits for g, _ in runs], axis=0)
        print(f"  {name:<12} at the best cafe on {visits[2]:>3.0f} of 365 days, {np.mean([m[-1] for _, m in runs]):>4.1f} good visits missed")

    print("\nOne year of the imaginative guest")
    for days in (10, 50, 365):
        g, _ = year(GUESTS["imaginative"], days, 3)
        print(f"  after {days:>3} days: visits {g.visits.tolist()}, thinks " + ", ".join(f"{(x + 1) / (v + 2):.0%}" for x, v in zip(g.good, g.visits, strict=True)))

    print("\nA longer time")
    for name in ("curious", "imaginative"):
        m = np.mean([year(GUESTS[name], 3000, s)[1] for s in range(40)], axis=0)
        print(f"  {name:<12} missed after 300 days {m[299]:.0f}, after 1,000 {m[999]:.0f}, after 3,000 {m[2999]:.0f}")


if __name__ == "__main__":
    main()
