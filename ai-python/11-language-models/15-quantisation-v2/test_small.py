"""Tests of the ladder for language models."""

import random

import pytest
import torch
from small import Coarse, Rounded, Writer, good, ladder, learn, room, shrink, surprise, tale

torch.set_num_threads(2)


@pytest.mark.parametrize("bits", [2, 4, 8])
def test_the_layer_holds_the_rounded_weights(bits):
    old = torch.nn.Linear(64, 16)
    q, step = ladder(old.weight.data, bits)
    c = Coarse(old, bits)
    assert torch.allclose(c.weight(), (q * step).flatten(1), rtol=2e-3, atol=1e-5) and ((c.weight() - old.weight).abs() <= step.max() * 0.6).all()


def test_slopes_pass_through():
    w = torch.randn(4, 32, requires_grad=True)
    (Rounded.apply(w, 2, 32) * 3).sum().backward()
    assert (w.grad == 3).all()


def test_less_room_and_almost_as_good():
    r = random.Random(0)
    net = Writer()
    learn(net, [tale(r) for _ in range(800)], 300)
    new = [tale(random.Random(i)) for i in range(9000, 9030)]
    small = shrink(net, 4)
    assert room(shrink(net, 8)) < 0.3 * room(net) and room(small) < 0.17 * room(net)
    assert surprise(small, new) < surprise(net, new) + 0.1 and 0 <= good(small, 20) <= 1
