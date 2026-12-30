"""Tests of the rule."""

import numpy as np
import pytest
from scaling import average, best_split, error, rule


def test_the_rule_is_found():
    n = np.array([1, 10, 100, 1000])
    assert rule(n, 5 / n**0.7) == pytest.approx((5, 0.7))


def test_the_same_dice_give_the_same_error():
    assert error(10, 50, 3) == error(10, 50, 3) != error(10, 50, 4)


def test_more_weights_help_only_with_enough_examples():
    assert average(64, 5000) < average(16, 5000) and average(64, 60) > average(16, 60)


def test_with_a_larger_budget_the_best_model_is_larger():
    best = [min(best_split(b, [8, 16, 32, 64]), key=lambda t: t[2])[0] for b in (10_000, 300_000)]
    assert best[0] < best[1]
