"""Tests of the inventor and the judge."""

import pytest
import torch
from invent import Inventor, Judge, digits, learn

torch.set_num_threads(1)
X, Y, TX, TY = digits()


def test_the_judge():
    j = Judge(X, Y)
    clear, which = j.sees(TX)
    assert clear.float().mean() > 0.8 and (which == TY).float().mean() > 0.95 and j.report(torch.rand(50, 64))[0] == 0


def test_the_order_is_zero_only_for_the_cloud_in_the_middle():
    net = Inventor(door=2)
    net.pack[-1].weight.data.zero_()
    net.pack[-1].bias.data.zero_()
    assert net.loss(X[:5])[1].item() == pytest.approx(0)
    net.pack[-1].bias.data[0] = 2
    assert net.loss(X[:5])[1].item() == pytest.approx(2)


def test_clouds_invent_better_than_points():
    j, marks = Judge(X, Y), []
    for tidy in (0.0, 0.15):
        net = Inventor(tidy=tidy)
        learn(net, X, 30)
        marks.append(j.report(net.invent(500))[0])
    assert marks[1] > marks[0] + 0.1
