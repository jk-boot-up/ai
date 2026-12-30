"""Tests of the habit."""

import numpy as np
import pytest
from habit import Habit, games, learn, still_to_come


def test_more_of_it_is_the_slope_of_the_log_chance():
    h, s = Habit(), np.array([[0.3, -0.5, 0.1, 0.8]])
    h.w = np.array([0.2, -0.1, 0.5, 0.3])

    def log(right):
        p = h.chance(s)[0]
        return np.log(p if right else 1 - p)
    for right in (True, False):
        g = h.more_of_it(s, np.array([right]))[0]
        for i in range(4):
            h.w[i] += 1e-6
            up = log(right)
            h.w[i] -= 2e-6
            down = log(right)
            h.w[i] += 1e-6
            assert g[i] == pytest.approx((up - down) / 2e-6, abs=1e-6)


def test_still_to_come():
    assert still_to_come(3, 0.5).tolist() == [1.75, 1.5, 1]


def test_games_end():
    S, A = games(Habit(), 5, 0)
    assert len(S) == 5 and all(len(s) == len(a) < 200 for s, a in zip(S, A, strict=True))


def test_it_learns():
    assert np.mean(learn(Habit())[-3:]) > 150
