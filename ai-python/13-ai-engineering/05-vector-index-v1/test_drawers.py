"""Tests of the drawers."""

import numpy as np
import pytest
from drawers import Drawers, compare, look_at_all, many, nearest


@pytest.fixture(scope="module")
def shelf():
    x = many(20_000, 100)
    return x, Drawers(x, 50, 5000)


def test_looking_at_all_finds_itself(shelf):
    x, _ = shelf
    got = look_at_all(x, x[123], 5)
    assert got[0] == 123 and (np.diff(x[got] @ x[123]) <= 0).all()


def test_everybody_is_in_exactly_one_drawer(shelf):
    x, index = shelf
    assert sorted(index.order.tolist()) == list(range(len(x))) and index.sizes().sum() == len(x)


def test_all_drawers_open_is_exact(shelf):
    x, index = shelf
    q = many(5, 100, seed=1)
    assert compare(index, q, [look_at_all(x, v) for v in q], 50)[0] == 1


def test_more_drawers_find_more(shelf):
    x, index = shelf
    q = many(40, 100, seed=1)
    truth = [look_at_all(x, v) for v in q]
    one, eight = compare(index, q, truth, 1), compare(index, q, truth, 8)
    assert one[0] <= eight[0] and one[1] < eight[1] < 0.5


def test_new_ones_are_found():
    x = many(3000, 30)
    index, new = Drawers(x, 20, 2000), many(10, 30, seed=5)
    index.add(new)
    assert index.search(new[3], 1)[0][0] == 3003 and len(nearest(new, index.centres, 3)) == 10
