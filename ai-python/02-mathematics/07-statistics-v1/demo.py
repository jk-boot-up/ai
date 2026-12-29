"""Follows a shop that has made its web page new, and wants to know whether it sells more."""

import random

from compare import likely_range, lucky_share, rate, visitors


def report(name: str, old: list[int], new: list[int], rounds: int) -> None:
    low, high = likely_range(old, new, rounds, seed=2)
    print(f"  {name}: {rate(old):.0%} and {rate(new):.0%}, luck does it in {lucky_share(old, new, rounds, seed=1):.1%} of all rounds, true difference from {low * 100:+.0f} to {high * 100:+.0f}")


def main() -> None:
    old, new = visitors(10, 100), visitors(16, 100)
    print("The new page sells more")
    print(f"  old page: {sum(old)} of {len(old)} visitors bought something")
    print(f"  new page: {sum(new)} of {len(new)} visitors bought something")

    print("\nCould it be luck")
    share = lucky_share(old, new, 5000, seed=1)
    print(f"  shuffled 5,000 times: a difference of 6 or more came up in {share:.0%} of all rounds")
    print("  that happens too often to be sure")

    print("\nThe true difference")
    low, high = likely_range(old, new, 5000, seed=2)
    print(f"  probably between {low * 100:+.0f} and {high * 100:+.0f} buyers in a hundred")
    print(f"  no difference at all is possible: {low <= 0 <= high}")

    print("\nThe same with more visitors")
    for size, rounds in ((100, 2000), (500, 1000), (2000, 400)):
        report(f"{size:>5,} visitors each", visitors(size // 10, size), visitors(size * 16 // 100, size), rounds)

    print("\nLooking too often")
    found = sum(lucky_share(one, other, 200, seed=i) < 0.05 for i, (one, other) in enumerate(equal_pages(100)))
    print(f"  100 pairs of pages that are really the same: {found} of them look different by luck")


def equal_pages(pairs: int) -> list[tuple[list[int], list[int]]]:
    rng = random.Random(9)
    return [tuple([int(rng.random() < 0.1) for _ in range(200)] for _ in range(2)) for _ in range(pairs)]


if __name__ == "__main__":
    main()
