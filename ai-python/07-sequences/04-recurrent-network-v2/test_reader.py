"""Tests of the library form."""

import pytest
import torch
from reader import Sorter, Writer, learn, names, right, sort_loss


def test_the_filling_does_not_change_the_answer():
    net = Sorter()
    assert net(["rosa", "graniteon"])[0].tolist() == pytest.approx(net(["rosa"])[0].tolist(), abs=1e-5)


def test_the_order_of_the_letters_matters():
    net = Sorter()
    assert not torch.allclose(net(["rosa"]), net(["asor"]))


def test_it_sorts():
    data, net = names(400, 0), Sorter()
    learn(net, data, lambda p: sort_loss(net, p), rounds=10)
    assert right(net, names(200, 1)) > 0.9


def test_step_by_step_is_the_same_as_all_at_once():
    pen, x = Writer(), torch.tensor([[0, 5, 9, 2]])
    whole, h = pen(x)[0], None
    for i in range(4):
        out, h = pen(x[:, i : i + 1], h)
    assert torch.allclose(out[0, 0], whole[0, 3], atol=1e-6)


def test_the_writer_learns():
    pen, stones = Writer(), [w for w, y in names(200, 0) if y]
    h = learn(pen, stones, pen.loss, rounds=10)
    assert h[-1] < h[0] / 1.5
