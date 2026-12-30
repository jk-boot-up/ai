"""Tests of the town and the driver."""

import pytest
from taxi import Driver, Town, drive, exam, school


def test_walls_and_edges():
    t = Town()
    t.new()
    t.r, t.c = 0, 1
    t.act(2)
    assert (t.r, t.c) == (0, 1)
    t.act(0)
    assert (t.r, t.c) == (0, 1)
    t.act(1)
    assert (t.r, t.c) == (1, 1)


def test_a_whole_ride_by_hand():
    t = Town()
    t.new()
    t.r, t.c, t.guest, t.goal = 1, 0, 0, 2
    pays = [t.act(a) for a in (0, 4, 1, 1, 1, 1, 5)]
    assert [p for _, p, _ in pays] == [-1] * 6 + [20] and pays[-1][2]


def test_every_situation_has_its_own_number():
    t, seen = Town(), set()
    for r in range(5):
        for c in range(5):
            for guest in range(5):
                for goal in range(4):
                    t.r, t.c, t.guest, t.goal = r, c, guest, goal
                    seen.add(t.number())
    assert seen == set(range(Town.situations))


def test_one_lesson():
    d = Driver(step=0.5, patience=0.9)
    d.q[7] = [0, 4, 0, 0, 0, 0]
    assert d.learn(3, 1, -1, 7, False) == pytest.approx(2.6) and d.q[3, 1] == pytest.approx(1.3)


def test_it_learns_the_town():
    d, _ = school(2500)
    earned, steps = exam(d, 100)
    assert earned > 5 and steps < 16 and drive(Town(3), d)[0] > 0
