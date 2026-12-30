"""Tests of the library form."""

import pytest
import torch
from signals import asleep, blame, deep, learn, listen, rings
from torch import nn


def test_a_good_start_keeps_the_signal():
    X, _ = rings()
    assert 0.05 < listen(deep("relu"), X)[-1] < 5
    assert listen(deep("relu", "small"), X)[-1] < 1e-6


def test_the_ears_are_taken_off_again():
    net = deep("tanh", depth=3)
    listen(net, rings()[0])
    assert all(not m._forward_hooks for m in net)


def test_sigmoid_loses_the_blame():
    X, y = rings()
    b = blame(deep("sigmoid"), X, y)
    assert b[0] < 1e-6 < 1e-3 < b[-1]


def test_who_is_asleep():
    net = nn.Sequential(nn.Linear(1, 2), nn.ReLU())
    with torch.no_grad():
        net[0].weight.copy_(torch.tensor([[1.0], [0.0]]))
        net[0].bias.copy_(torch.tensor([0.0, -1.0]))
    assert asleep(net, torch.tensor([[1.0], [-1.0]])) == pytest.approx(0.5)


def test_it_learns_with_a_good_start():
    X, y = rings()
    assert learn(deep("relu"), X, y)[-1] < 0.1 < 0.6 < learn(deep("sigmoid"), X, y)[-1]
