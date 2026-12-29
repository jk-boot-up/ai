"""Tests of the library form, also against shuffling."""

import numpy as np
import pytest
from compare import compare_amounts, compare_rates, noticed, visitors_needed


def by_shuffling(a, n, b, m, rounds=20_000):
    rng = np.random.default_rng(0)
    drawn = rng.hypergeometric(a + b, n + m - a - b, n, rounds)
    seen = abs(b / m - a / n)
    return np.mean(np.abs((a + b - drawn) / m - drawn / n) >= seen - 1e-12)


@pytest.mark.parametrize("n", [100, 500])
def test_the_same_answer_as_shuffling(n):
    answer = compare_rates(n // 10, n, n * 16 // 100, n)
    assert answer.luck == pytest.approx(by_shuffling(n // 10, n, n * 16 // 100, n), abs=0.02)


def test_no_difference_is_all_luck():
    answer = compare_rates(10, 100, 10, 100)
    assert answer.difference == 0 and answer.luck == pytest.approx(1)
    assert answer.low == pytest.approx(-answer.high)


def test_the_plan_is_kept():
    assert noticed(0.10, 0.16, visitors_needed(0.10, 0.16), 1000, 3) == pytest.approx(0.8, abs=0.06)


def test_half_the_difference_needs_about_four_times_the_visitors():
    assert visitors_needed(0.1, 0.12) / visitors_needed(0.1, 0.14) == pytest.approx(4, abs=0.5)
    with pytest.raises(ValueError):
        visitors_needed(0.1, 0.1)


def test_amounts():
    rng = np.random.default_rng(1)
    same, other = rng.normal(10, 2, 200), rng.normal(12, 2, 200)
    answer = compare_amounts(same, other)
    assert answer.low < 2 < answer.high and answer.luck < 0.001
    assert compare_amounts(same, same).luck == pytest.approx(1)
