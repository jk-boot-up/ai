"""Tests of all four ways, also against PyTorch."""

import numpy as np
import pytest
import torch
from demo import START, hikers
from downhill import Adam, Ball, OwnSteps, Plain, steps_needed, valley, valley_slope, walk

PAIRS = [
    (Plain(0.01), lambda p: torch.optim.SGD(p, lr=0.01)),
    (Ball(0.01), lambda p: torch.optim.SGD(p, lr=0.01, momentum=0.9)),
    (OwnSteps(0.05), lambda p: torch.optim.RMSprop(p, lr=0.05)),
    (Adam(0.05), lambda p: torch.optim.Adam(p, lr=0.05)),
]


@pytest.mark.parametrize("ours, make", PAIRS)
def test_the_same_way_as_pytorch(ours, make):
    w = torch.tensor(START, dtype=torch.float64, requires_grad=True)
    theirs = make([w])
    for _ in range(50):
        theirs.zero_grad()
        ((w[0] ** 2 + 50 * w[1] ** 2) / 2).backward()
        theirs.step()
    assert walk(ours, valley_slope, START, 50)[-1] == pytest.approx(w.detach().numpy(), abs=1e-6)


def test_the_slope_by_trying():
    w = np.array([1.3, -0.4])
    for i in range(2):
        d = np.eye(2)[i] * 1e-6
        assert (valley(w + d) - valley(w - d)) / 2e-6 == pytest.approx(valley_slope(w)[i], abs=1e-4)


def test_everybody_gets_far_down():
    for way in hikers().values():
        assert valley(walk(way, valley_slope, START, 1000)[-1]) < 0.3


def test_steps_needed():
    path = np.array([[3.0, 0], [0.01, 0], [2, 0], [0.01, 0], [0, 0]])
    assert steps_needed(path, valley) == 3 and steps_needed(path[:3], valley) is None
