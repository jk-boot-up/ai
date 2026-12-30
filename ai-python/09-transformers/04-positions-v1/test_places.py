"""Tests of the places."""

import numpy as np
import pytest
from places import clocks, meaning, points, turn

X = np.random.default_rng(0).normal(size=(6, 16))


def test_the_clocks():
    c = clocks(50)
    assert c[0].tolist() == [0, 1] * 8 and np.abs(c).max() <= 1 and c[3, 0] == pytest.approx(np.sin(3))


def test_only_the_distance_matters_if_words_are_turned():
    assert points(X, "turned") == pytest.approx(points(X, "turned", start=77))
    assert not np.allclose(points(X, "clocks"), points(X, "clocks", start=77))


def test_turning_back():
    p = np.arange(6)
    assert turn(turn(X, p), -p) == pytest.approx(X)


@pytest.mark.parametrize("kind, same", [("none", True), ("clocks", False), ("turned", False)])
def test_who_bites_whom(kind, same):
    assert np.allclose(meaning("the dog bites the man", kind), meaning("the man bites the dog", kind)) == same
