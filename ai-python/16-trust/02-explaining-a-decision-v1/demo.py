"""Follows somebody who was turned down, and wants to know why."""

import numpy as np
from reasons import COLUMNS, fair_shares, for_everybody, one_at_a_time, people, points, what_would_help


def main() -> None:
    others = people()
    ben = np.array([2700.0, 5000.0, 4500.0, 1.0])
    print("Turned down")
    print("  " + ", ".join(f"{c} {v:,.0f}" for c, v in zip(COLUMNS, ben, strict=True)))
    print(f"  the model says {points(ben)[0]:.0f} of 100, and from 50 on, there is a loan")
    print(f"  the average of all people is {points(others).mean():.0f}")

    gap = points(ben)[0] - points(others).mean()
    single = one_at_a_time(ben, others)
    print("\nHide one thing at a time")
    for c, v in single.items():
        print(f"  {c:<17} {v:>+6.1f}")
    print(f"  together {sum(single.values()):+.1f}, but the difference from the average is {gap:+.1f}")

    fair = fair_shares(ben, others)
    print("\nShare it out fairly")
    for c, v in fair.items():
        print(f"  {c:<17} {v:>+6.1f}")
    print(f"  together {sum(fair.values()):+.1f}, exactly the difference")

    print("\nWhat would have to be different")
    for c, up in (("income", True), ("savings", True), ("debts", False), ("years in the job", True)):
        v = what_would_help(ben, c, up)
        print(f"  {c:<17} " + (f"{v:,.0f} would be enough" if v is not None else "alone, this does not help"))

    print("\nThe same for everybody")
    for c, v in sorted(for_everybody(others[:60], others[:100]).items(), key=lambda t: -t[1]):
        print(f"  {c:<17} moves the answer by {v:.1f} on average")


if __name__ == "__main__":
    main()
