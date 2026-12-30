"""Tests of the caps."""

import copy

import torch
from addon import Model, count, learn, prepare, put_on, right, task

torch.set_num_threads(2)


def test_a_new_cap_changes_nothing():
    m, (x, _) = Model(), task(0, 5)
    before = m(x)
    holders = prepare(m)
    for h in holders:
        h.add("a", 2, 4.0)
    put_on(holders, "a")
    assert torch.equal(m(x), before) and count(m)[1] < 0.1 * count(m)[0]


def test_only_the_cap_learns_and_without_it_everything_is_as_before():
    m, (x, _) = Model(), task(0, 5)
    base = copy.deepcopy(m)
    holders = prepare(m)
    for h in holders:
        h.add("a", 2, 4.0)
    put_on(holders, "a")
    learn(m, 1, 10)
    assert not torch.allclose(m(x), base(x))
    put_on(holders, "")
    assert torch.equal(m(x), base(x))


def test_a_cap_learns_the_new_code():
    m = Model()
    learn(m, 0, 400)
    before = right(m, 1)
    holders = prepare(m)
    for h in holders:
        h.add("a", 4, 8.0)
    put_on(holders, "a")
    learn(m, 1, 200, 0.01)
    assert right(m, 1) > before + 0.2
