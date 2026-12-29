"""Tests of the shuffling and of the range of the true difference."""

from math import comb

import pytest
from compare import likely_range, lucky_share, rate, visitors


def exact(a, b, n):
    """The true share for two groups of n: every way to deal the cards, counted."""
    total = comb(2 * n, n)
    return sum(comb(a + b, k) * comb(2 * n - a - b, n - k) for k in range(max(0, a + b - n), min(n, a + b) + 1) if abs(a + b - 2 * k) >= abs(a - b)) / total


def test_rate_and_visitors():
    assert visitors(2, 5) == [1, 1, 0, 0, 0]
    assert rate(visitors(2, 5)) == 0.4


@pytest.mark.parametrize(("a", "b", "n"), [(10, 16, 100), (3, 9, 30), (5, 5, 20)])
def test_shuffling_comes_close_to_counting_every_deal(a, b, n):
    assert lucky_share(visitors(a, n), visitors(b, n), 4000, 0) == pytest.approx(exact(a, b, n), abs=0.03)


def test_no_difference_is_always_luck():
    assert lucky_share(visitors(5, 50), visitors(5, 50), 200, 0) == 1


def test_a_huge_difference_is_never_luck():
    assert lucky_share(visitors(0, 50), visitors(50, 50), 500, 0) == 0


def test_the_pages_can_be_swapped():
    old, new = visitors(10, 100), visitors(16, 100)
    assert lucky_share(old, new, 3000, 1) == pytest.approx(lucky_share(new, old, 3000, 2), abs=0.04)


def test_the_range_holds_the_difference_and_shrinks_with_more_visitors():
    low, high = likely_range(visitors(10, 100), visitors(16, 100), 1000, 0)
    assert low < 0.06 < high
    narrow = likely_range(visitors(100, 1000), visitors(160, 1000), 300, 0)
    assert narrow[1] - narrow[0] < (high - low) / 2
