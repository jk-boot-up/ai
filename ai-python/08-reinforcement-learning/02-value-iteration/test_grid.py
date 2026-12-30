"""Tests of the planner."""

import random

import pytest
from grid import WAYS, Grid, best_ways, policy_iteration, value_iteration, walk, worth


def test_the_outcomes():
    g = Grid()
    for s in g.squares:
        for w in WAYS:
            assert sum(p for p, _ in g.outcomes(s, w)) == pytest.approx(1)
    assert g.move((0, 0), "up") == (0, 0) and g.move((0, 1), "down") == (0, 1)


def test_nothing_changes_at_the_end():
    g = Grid()
    v, _, _ = value_iteration(g)
    for s in g.squares:
        if s not in g.end:
            assert v[s] == pytest.approx(max(worth(g, v, s, w, 0.95) for w in WAYS), abs=1e-5)


def test_on_dry_ground_it_takes_the_shortest_way():
    g = Grid(slip=0)
    assert walk(g, best_ways(g, value_iteration(g)[0]), random.Random(0)) == (True, 3)


def test_both_methods_agree():
    g = Grid()
    v = value_iteration(g)[0]
    plan, _ = policy_iteration(g)
    assert all(worth(g, v, s, w, 0.95) == pytest.approx(v[s], abs=1e-4) for s, w in plan.items())
