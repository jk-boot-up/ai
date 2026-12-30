"""Tests of the sliding window."""

import numpy as np
import pytest
from scipy.signal import correlate2d
from window import BLUR, UPRIGHT, edges, find, photo, slide, strongest


@pytest.mark.parametrize("window", [BLUR, UPRIGHT, np.arange(20.0).reshape(4, 5)])
def test_the_same_as_scipy(window):
    p = photo(16)
    assert slide(p, window) == pytest.approx(correlate2d(p, window, mode="valid"))


def test_borders_and_steps():
    p = np.arange(49.0).reshape(7, 7)
    assert slide(p, BLUR, edge=1).shape == (7, 7) and slide(p, BLUR, stride=2).shape == (3, 3)
    assert slide(p, BLUR, stride=2) == pytest.approx(slide(p, BLUR)[::2, ::2])


def test_a_moved_picture_gives_a_moved_answer():
    p = np.random.default_rng(0).random((10, 10))
    assert slide(np.roll(p, 1, axis=1), UPRIGHT)[:, 1:] == pytest.approx(slide(p, UPRIGHT)[:, :-1])


def test_no_edge_in_a_plain_picture():
    assert edges(np.full((6, 6), 0.7)) == pytest.approx(np.zeros((4, 4)), abs=1e-12)


def test_strongest():
    assert strongest(np.array([[1, 2, 5, 0], [3, 0, 1, 1]])).tolist() == [[3, 5]]


def test_find():
    p = photo(16)
    assert find(p, p[10:15, 20:25]) == (10, 20)
