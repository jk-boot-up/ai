"""Tests of the forecasts."""

import numpy as np
import pytest
from demo import ice_cream
from sales import WEEK, Forecaster, rolling_exam, same_as_last_week, smooth


def test_the_same_as_last_week_goes_on_for_ever():
    s = np.arange(14.0)
    assert same_as_last_week(s, 9).tolist() == [7, 8, 9, 10, 11, 12, 13, 7, 8]


def test_smoothing_by_hand():
    assert smooth(np.array([10.0, 20, 20]), 0.5).tolist() == [10, 15, 17.5]
    assert smooth(np.array([3.0, 9, 1]), 1).tolist() == [3, 9, 1]


def test_a_perfect_pattern_is_continued_perfectly():
    t = np.arange(20 * WEEK)
    s = 50 + 2.0 * t + np.array([0, 5, 0, -5, 0, 10, -10])[t % WEEK]
    model = Forecaster().fit(s[:-WEEK])
    assert [model.ahead(d) for d in range(1, 8)] == pytest.approx(s[-WEEK:].tolist(), abs=0.5)


def test_the_exam_never_looks_ahead():
    seen = []
    rolling_exam(np.arange(35.0), lambda s, n: (seen.append(len(s)), np.zeros(n))[1], 14)
    assert seen == [14, 21, 28]


@pytest.mark.parametrize("seed", range(4))
def test_it_beats_last_week(seed):
    s = ice_cream(20, seed)
    ours = rolling_exam(s, lambda p, n: np.array([m.ahead(d) for m in [Forecaster().fit(p)] for d in range(1, n + 1)]), 42)
    assert ours < rolling_exam(s, same_as_last_week, 42)
