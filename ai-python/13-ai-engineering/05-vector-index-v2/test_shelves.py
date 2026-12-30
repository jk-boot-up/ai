"""Tests of the shelves."""

import faiss
import numpy as np
import pytest
from shelves import all_of_them, drawers, found, look_again, many, megabytes, paths, short_notes


@pytest.fixture(scope="module")
def world():
    x, q = many(20_000, 100), many(50, 100, seed=1)
    return x, q, all_of_them(x).search(q, 10)[1]


def test_the_honest_shelf_agrees_with_numpy(world):
    x, q, truth = world
    assert (np.argmax(q @ x.T, 1) == truth[:, 0]).mean() > 0.95 and found(all_of_them(x), q, truth) == 1


@pytest.mark.parametrize("make, least", [(lambda x: drawers(x, 32), 0.9), (paths, 0.7)])
def test_quick_shelves_find_nearly_all(world, make, least):
    x, q, truth = world
    assert found(make(x), q, truth) > least


def test_short_notes_are_small_and_a_second_look_helps(world):
    x, q, truth = world
    rough = short_notes(x, 32)
    assert megabytes(rough) < megabytes(all_of_them(x)) / 5 and look_again(rough, x, q, truth, 100) > found(rough, q, truth)


def test_all_drawers_open_is_exact(world):
    x, q, truth = world
    assert found(drawers(x, 16, 16), q, truth) > 0.999


def test_saving(world):
    x, q, _ = world
    index = drawers(x, 16)
    again = faiss.deserialize_index(faiss.serialize_index(index))
    assert (again.search(q, 5)[1] == index.search(q, 5)[1]).all()
