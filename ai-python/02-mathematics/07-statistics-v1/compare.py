"""Is the new page better, or was it luck? Answered by shuffling, without any formula."""

import random


def rate(visitors: list[int]) -> float:
    """The share of visitors who bought something: 1 for yes, 0 for no."""
    return sum(visitors) / len(visitors)


def lucky_share(old: list[int], new: list[int], rounds: int, seed: int) -> float:
    """How often is pure luck as good as what we saw?

    If the pages were the same, the labels "old" and "new" would mean nothing. So shuffle them, compare again, and count how often the
    difference is at least as large, in either direction. This is the p-value of a permutation test. O(rounds * visitors).
    """
    seen = abs(rate(new) - rate(old))
    everybody, rng, as_large = old + new, random.Random(seed), 0
    for _ in range(rounds):
        rng.shuffle(everybody)
        difference = abs(rate(everybody[len(old):]) - rate(everybody[: len(old)]))
        as_large += difference >= seen - 1e-12
    return as_large / rounds


def likely_range(old: list[int], new: list[int], rounds: int, seed: int, sure: float = 0.95) -> tuple[float, float]:
    """The range in which the true difference probably lies: draw visitors again with replacement, and keep the middle part."""
    rng = random.Random(seed)
    differences = sorted(rate(rng.choices(new, k=len(new))) - rate(rng.choices(old, k=len(old))) for _ in range(rounds))
    cut = int(rounds * (1 - sure) / 2)
    return differences[cut], differences[-cut - 1]


def visitors(bought: int, total: int) -> list[int]:
    return [1] * bought + [0] * (total - bought)
