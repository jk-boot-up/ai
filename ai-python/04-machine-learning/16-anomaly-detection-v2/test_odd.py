"""Tests of the library form."""

import numpy as np
from odd import card, forest, found, only_amount, quality


def test_found_and_quality_by_hand():
    score, truth = np.array([0.9, 0.1, 0.8, 0.2]), np.array([True, False, False, True])
    assert found(score, truth, 1) == 1 and found(score, truth, 2) == 1 and found(score, truth, 4) == 2
    assert quality(score, truth) == (1 + 2 / 3) / 2


def test_the_data():
    X, theft = card(1000, 10)
    assert X.shape == (1010, 4) and theft.sum() == 10


def test_the_forest_beats_the_simple_rule_on_new_data():
    X, theft = card(seed=3)
    assert quality(forest(X), theft) > quality(only_amount(X), theft) + 0.1
