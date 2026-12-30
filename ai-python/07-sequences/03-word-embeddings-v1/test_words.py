"""Tests of the points."""

import numpy as np
import pytest
from words import ANIMALS, Words, texts


@pytest.fixture(scope="module")
def w():
    return Words(texts())


def test_neighbours_go_both_ways(w):
    assert np.array_equal(w.counts, w.counts.T)


def test_counting():
    t = Words([["a", "b", "c", "d"]], near=1, numbers=2)
    assert t.counts[t.place["b"]].tolist() == [1, 0, 1, 0]


def test_chance_is_not_surprising():
    assert Words.surprising(np.ones((3, 3))).max() == 0


def test_animals_stay_together(w):
    assert {x for x, _ in w.nearest(w["cow"], 4, ("cow",))} == set(ANIMALS) - {"cow"}


def test_queen(w):
    assert w.is_to("man", "woman", "king")[0][0] == "queen"
