"""Tests of the brick and the tower."""

import pytest
import torch
from block import SECRET, Block, Tower, learn, recipes, right


def test_the_task():
    x, y = recipes(4)
    assert y[2, 5] == SECRET[x[2, 5], x[2, 4], x[2, 3]] and y[1, 0] == SECRET[x[1, 0], 0, 0]


@pytest.mark.parametrize("without", ["", "looking", "thinking", "shortcuts", "tidying"])
def test_the_shape_stays_the_same(without):
    assert Block(16, without=without)(torch.randn(2, 5, 16)).shape == (2, 5, 16)


def test_nobody_sees_the_future():
    net, (x, _) = Tower(2), recipes(3)
    z = x.clone()
    z[:, 6:] = 0
    assert torch.allclose(net(x)[:, :6], net(z)[:, :6], atol=1e-5)


def test_looking_and_thinking_are_both_needed():
    torch.set_num_threads(1)
    marks = {}
    for without in ("", "looking", "thinking"):
        net = Tower(1, without=without)
        learn(net, 300)
        marks[without] = right(net)
    assert marks[""] > 0.9 and marks["looking"] < 0.4 and marks["thinking"] < marks[""] - 0.1
