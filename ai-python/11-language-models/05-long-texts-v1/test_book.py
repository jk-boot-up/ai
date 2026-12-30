"""Tests of reading long texts."""

import numpy as np
import pytest
from book import full, haystack, in_portions, looks, reach, telegraph, window

Q, K, V = haystack(120, 30)


@pytest.mark.parametrize("portion", [1, 7, 120, 500])
def test_portions_change_nothing(portion):
    assert in_portions(Q, K, V, portion)[0] == pytest.approx(full(Q, K, V)[0])


def test_a_window_as_large_as_the_text_is_the_same():
    out, seen = window(Q, K, V, 120)
    assert out == pytest.approx(full(Q, K, V)[0]) and seen == looks(120)


def test_a_small_window_does_not_see_the_needle_but_the_board_does():
    assert window(Q, K, V, 20)[0][-1, 0] == 0 and window(Q, K, V, 20, 31)[0][-1, 0] > 0.1


@pytest.mark.parametrize("floors, back", [(1, 5), (3, 10), (4, 2)])
def test_the_reach(floors, back):
    assert telegraph(200, floors, back) == reach(floors, back)


def test_the_looks():
    assert np.tri(9).sum() == looks(9)
