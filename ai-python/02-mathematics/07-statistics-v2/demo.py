"""Follows the shop again, this time with the tools of a library, and plans the next test before it begins."""

import numpy as np
from compare import compare_amounts, compare_rates, noticed, visitors_needed


def main() -> None:
    print("The same question, one line of code")
    for n in (100, 500, 2000):
        a = compare_rates(n // 10, n, n * 16 // 100, n)
        print(f"  {n:>5,} visitors each: difference {a.difference * 100:+.0f}, from {a.low * 100:+.1f} to {a.high * 100:+.1f}, luck {a.luck:.1%}")

    print("\nHow many visitors are needed")
    for q in (0.20, 0.16, 0.12, 0.11):
        print(f"  from 10% to {q:.0%}: {visitors_needed(0.10, q):>7,} visitors for each page")

    print("\nChecking the plan")
    n = visitors_needed(0.10, 0.16)
    print(f"  the pages really differ, 10% and 16%, {n} visitors each: noticed in {noticed(0.10, 0.16, n, 1000, 1):.0%} of 1,000 tests")
    print(f"  the same with 100 visitors each: noticed in {noticed(0.10, 0.16, 100, 1000, 1):.0%}")
    print(f"  the pages are the same: a false alarm in {noticed(0.10, 0.10, n, 1000, 2):.0%}")

    print("\nComparing amounts of money")
    rng = np.random.default_rng(8)
    old, new = rng.normal(40, 15, 60), rng.normal(48, 20, 60)
    a = compare_amounts(old, new)
    print(f"  average basket: {old.mean():.0f} and {new.mean():.0f} euros, difference {a.difference:+.1f}")
    print(f"  from {a.low:+.1f} to {a.high:+.1f}, luck {a.luck:.1%}")

    print("\nCertain is not important")
    a = compare_rates(100_000, 1_000_000, 101_000, 1_000_000)
    print(f"  a million visitors each: 10.0% and 10.1%, luck {a.luck:.1%}")
    print("  the difference is real, but only 1 buyer more in 1,000 visitors")


if __name__ == "__main__":
    main()
