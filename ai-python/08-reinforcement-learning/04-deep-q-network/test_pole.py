"""Tests of the world, the memory and the player."""

import numpy as np
import torch
from pole import Memory, Player, Poles, exam, school


def test_a_pole_falls_to_the_side_it_leans_to():
    w = Poles(1)
    w.s = np.array([[0, 0, 0.1, 0.0]])
    after, fell, _ = w.act(np.array([False]))
    after, _, _ = w.act(np.array([False]))
    assert after[0, 3] > 0 and not fell[0]


def test_time_is_limited_and_a_new_pole_starts():
    w = Poles(3, longest=5)
    over = [w.act(np.ones(3, bool))[2] for _ in range(5)]
    assert over[-1].all() and w.age.tolist() == [0, 0, 0]


def test_the_memory_overwrites_the_oldest():
    m = Memory(4)
    for i in range(3):
        m.add(np.full((2, 4), i), np.array([0, 1]), np.zeros((2, 4)), np.zeros(2))
    assert sorted(m.s[:, 0].tolist()) == [1, 1, 2, 2]


def test_it_learns_to_balance():
    torch.set_num_threads(1)
    p = Player()
    before = exam(p.choose)
    assert max(school(p, 1800, watch=600)) > max(100, before + 50)
