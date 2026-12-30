"""Tests of the waiter."""

import numpy as np
import pytest
from waiter import SAID, average_kindness, chance, guests, habits, kindness, learn, loss, say

OLD = habits()
PAIRS = guests(OLD, 30)


def test_kindness():
    assert kindness(SAID[0]) == 4 and kindness("what do you want now") == -4


def test_guests_choose_the_nicer_one():
    assert all(kindness(a) > kindness(b) for a, b in PAIRS)


def test_the_slopes():
    table = OLD + np.random.default_rng(0).normal(0, 0.3, OLD.shape)
    _, slope = loss(table, OLD, PAIRS, 0.7)
    for i, j in ((0, 3), (4, 5), (6, 1), (9, 9)):
        up, down = table.copy(), table.copy()
        up[i, j] += 1e-5
        down[i, j] -= 1e-5
        assert slope[i, j] == pytest.approx((loss(up, OLD, PAIRS, 0.7)[0] - loss(down, OLD, PAIRS, 0.7)[0]) / 2e-5, abs=1e-6)


def test_at_the_beginning_there_is_no_lead():
    assert loss(OLD, OLD, PAIRS, 1.0)[0] == pytest.approx(np.log(2))


def test_he_gets_nicer():
    new, history = learn(OLD, PAIRS)
    assert history[-1] < history[0] and average_kindness(new) > average_kindness(OLD) + 1
    assert chance(new, SAID[0])[0] > chance(OLD, SAID[0])[0] and say(new, np.random.default_rng(0))
