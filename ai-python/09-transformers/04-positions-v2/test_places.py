"""Tests of the three ways."""

import pytest
import torch
from places import Reader, clocks, learn, right, rows, turn


def test_the_task():
    x, y = rows(3, 9)
    assert (y[:, 3:] == x[:, :-3]).all() and (y[:, :3] == -100).all()


def test_only_the_distance_matters():
    q, k = torch.randn(16).repeat(40, 1), torch.randn(16).repeat(40, 1)
    p = turn(q) @ turn(k).T
    assert p[9, 4].item() == pytest.approx(p[33, 28].item(), abs=1e-4) and torch.allclose(turn(q).norm(dim=1), q.norm(dim=1))


def test_the_clocks():
    c = clocks(5, 8)
    assert c.shape == (5, 8) and c[0].tolist() == [0, 1] * 4


def test_places_are_needed_and_turning_goes_further():
    torch.set_num_threads(1)
    marks = {}
    for kind in ("none", "learned", "turned"):
        net = Reader(kind)
        learn(net, 250)
        marks[kind] = (right(net, 24), right(net, 72, 24))
    assert marks["none"][0] < 0.4 and marks["turned"][0] > 0.9 and marks["turned"][1] > marks["learned"][1] + 0.3
