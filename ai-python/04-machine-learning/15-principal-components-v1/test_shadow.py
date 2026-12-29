"""Tests of the directions, also against the library."""

import numpy as np
import pytest
from demo import leaves, marks
from shadow import Shadow, spread_along, strongest
from sklearn.decomposition import PCA


def test_spread_along_by_hand():
    X = np.array([[0.0, 0], [2, 0], [4, 0]])
    assert spread_along(X, (5, 0)) == pytest.approx(8 / 3) and spread_along(X, (0, 1)) == 0


def test_the_strongest_direction_of_a_plain_matrix():
    direction, value = strongest(np.diag([1.0, 5.0, 2.0]))
    assert direction == pytest.approx([0, 1, 0], abs=1e-6) and value == pytest.approx(5)


@pytest.mark.parametrize("make", [leaves, marks])
def test_the_same_as_the_library(make):
    X = make()
    ours, theirs = Shadow(2).fit(X), PCA(2).fit(X)
    assert ours.share == pytest.approx(theirs.explained_variance_ratio_, rel=1e-4)
    for a, b in zip(ours.directions, theirs.components_, strict=True):
        assert abs(a @ b) == pytest.approx(1, abs=1e-4)


def test_no_other_direction_shows_more():
    X = leaves()
    best = Shadow(1).fit(X).spread[0]
    assert all(spread_along(X, (np.cos(t), np.sin(t))) <= best + 1e-9 for t in np.linspace(0, np.pi, 60))


def test_all_directions_together_lose_nothing():
    X = marks()
    s = Shadow(5).fit(X)
    assert s.share.sum() == pytest.approx(1)
    assert np.allclose(s.rebuild(s.flatten(X)), X, atol=1e-3)
    assert np.allclose(s.directions @ s.directions.T, np.eye(5), atol=1e-3)
