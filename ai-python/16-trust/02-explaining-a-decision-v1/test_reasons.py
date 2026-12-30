"""Tests of the reasons."""

import numpy as np
import pytest
from reasons import COLUMNS, LIMIT, fair_shares, for_everybody, one_at_a_time, people, points, what_would_help, without

OTHERS = people(80)
BEN = np.array([2700.0, 5000.0, 4500.0, 1.0])


def test_all_known_is_the_answer_and_nothing_known_is_the_average():
    assert without(BEN, OTHERS, (0, 1, 2, 3)) == pytest.approx(points(BEN)[0]) and without(BEN, OTHERS, ()) == pytest.approx(points(OTHERS).mean())


@pytest.mark.parametrize("i", range(5))
def test_fair_shares_always_add_up(i):
    assert sum(fair_shares(OTHERS[i], OTHERS).values()) == pytest.approx(points(OTHERS[i])[0] - points(OTHERS).mean())


def test_one_at_a_time_does_not_add_up():
    assert abs(sum(one_at_a_time(BEN, OTHERS).values()) - (points(BEN)[0] - points(OTHERS).mean())) > 1


def test_the_advice_really_helps():
    v = what_would_help(BEN, "debts", False)
    x = BEN.copy()
    x[2] = v
    assert points(BEN)[0] < LIMIT <= points(x)[0] and what_would_help(np.array([1000, 0, 50_000, 0.0]), "years in the job", True, 30) is None


def test_every_column_is_ranked():
    assert set(for_everybody(OTHERS[:5], OTHERS)) == set(COLUMNS)
