"""Tests of both ways."""

import numpy as np
import pytest
from demo import payments
from odd import Isolation, cuts_until_alone, expected_cuts, how_odd, usual


def test_usual_by_hand():
    assert usual(np.array([1.0, 2, 3, 4, 100])) == (3, 1)
    assert how_odd(np.array([1.0, 2, 3, 4, 100]), [3, 3 + 1.4826])[1] == pytest.approx(1)


def test_one_crazy_value_does_not_change_the_usual():
    calm = np.array([10.0, 11, 12, 13, 14])
    assert usual(np.append(calm[:-1], 10_000)) == usual(calm)


def test_expected_cuts():
    assert expected_cuts(1) == 0 and expected_cuts(2) == pytest.approx(2 * 0.5772156649 - 1)
    assert expected_cuts(1000) > expected_cuts(100)


def test_equal_points_do_not_hang():
    X = np.ones((5, 2))
    assert cuts_until_alone(X[0], X, np.random.default_rng(0), 10) == expected_cuts(5)


def test_a_far_point_is_alone_sooner():
    model = Isolation(60).fit(payments())
    far, near = model.score(np.array([[3.0, 900.0], [12.3, 12.0]]))
    assert far > 0.7 and near < 0.5


def test_an_odd_combination_is_found():
    near, odd = Isolation(200).fit(payments()).score(np.array([[18.5, 60.0], [12.3, 62.0]]))
    assert odd > near + 0.08
