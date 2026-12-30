"""Tests of the counter."""

import pytest
from counter import Visitor, full_bus, moving_stairs, one_by_one, report, visitors


@pytest.mark.parametrize("way", [one_by_one, full_bus, moving_stairs])
def test_everybody_is_served(way):
    assert all(v.came < v.first <= v.done for v in way(visitors(100)))


@pytest.mark.parametrize("way", [one_by_one, full_bus, moving_stairs])
def test_alone_all_ways_are_the_same(way):
    v = way([Visitor(100, 3)])[0]
    assert (v.first, v.done) == (121, 163)


def test_two_at_once():
    a, b = moving_stairs([Visitor(0, 1), Visitor(0, 2)])
    assert (a.done, b.done) == (22, 43)
    a, b = full_bus([Visitor(0, 1), Visitor(0, 2)])
    assert (a.done, b.done) == (22, 44)


def test_the_stairs_never_take_more_than_there_is_room():
    line = moving_stairs([Visitor(0, 10) for _ in range(5)], seats=2)
    assert line[2].first > line[0].done - 1e-9 and line[4].first > line[2].done - 1e-9


def test_each_way_is_better_than_the_one_before():
    a, b, c = (report(w(visitors())) for w in (one_by_one, full_bus, moving_stairs))
    assert a["first"] > b["first"] > c["first"] and a["speed"] < c["speed"]
