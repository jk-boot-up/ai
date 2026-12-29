"""Tests of the neighbours, the vote and the scale."""

import random

from demo import market, scaled
from fruit import Known, Scale, distance, guess, nearest, right

FEW = [Known((1.0, 1.0), "a"), Known((2.0, 2.0), "a"), Known((9.0, 9.0), "b")]


def test_nearest_is_the_same_as_sorting():
    rng, known = random.Random(0), market(60, 3)
    for _ in range(20):
        new = (rng.uniform(50, 300), rng.uniform(0, 10))
        assert [distance(i.fruit, new) for i in nearest(known, new, 7)] == sorted(distance(i.fruit, new) for i in known)[:7]


def test_the_vote():
    assert guess(FEW, (8.0, 8.0), 1) == "b"
    assert guess(FEW, (8.0, 8.0), 3) == "a"


def test_equal_votes_go_to_the_nearer_one():
    assert guess(FEW, (8.0, 8.0), 2) == "b"


def test_scale():
    scale = Scale.of(FEW)
    assert scale.apply((1.0, 1.0)) == (0, 0) and scale.apply((9.0, 5.0)) == (1, 0.5)
    assert Scale((3, 0), (3, 1)).apply((3, 1)) == (0, 1)


def test_one_scale_helps_and_a_known_fruit_is_known():
    known, new = market(90, 1), market(600, 2)
    scale = Scale.of(known)
    assert right(scaled(known, scale), scaled(new, scale), 5) > right(known, new, 5)
    assert right(known, known, 1) > 0.97
