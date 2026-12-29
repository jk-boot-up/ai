"""Tests of both halves of a round, and of the whole."""

import numpy as np
import pytest
from demo import TRUE, town
from kmeans import history, kmeans, middles, nearest, spread_start, walk


def test_nearest_and_middles_by_hand():
    X = np.array([[0.0, 0], [2, 0], [10, 0]])
    group = nearest(X, np.array([[1.0, 0], [9, 0]]))
    assert group.tolist() == [0, 0, 1]
    assert middles(X, group, np.zeros((2, 2))).tolist() == [[1, 0], [10, 0]]


def test_a_centre_without_points_stays():
    X = np.array([[0.0, 0], [1, 0]])
    assert middles(X, np.array([0, 0]), np.array([[0.0, 0], [50, 50]]))[1].tolist() == [50, 50]


@pytest.mark.parametrize("seed", range(5))
def test_the_total_never_grows(seed):
    X = np.random.default_rng(seed).random((80, 2))
    totals = [walk(X, g, c) for c, g in history(X, X[:5])]
    assert all(b <= a + 1e-12 for a, b in zip(totals, totals[1:], strict=False))


def test_it_finds_the_three_quarters():
    centres, group, _ = kmeans(town(), 3)
    assert sorted(np.bincount(group).tolist()) == [20, 20, 20]
    assert all(np.linalg.norm(centres - t, axis=1).min() < 0.5 for t in TRUE)


def test_as_many_centres_as_points_leave_nothing():
    X = np.random.default_rng(0).random((6, 2))
    assert kmeans(X, 6)[2] == pytest.approx(0)


def test_the_start_takes_different_points():
    X = np.array([[0.0, 0], [0, 0], [5, 5], [9, 0]])
    for seed in range(10):
        assert len(np.unique(spread_start(X, 3, np.random.default_rng(seed)), axis=0)) == 3
