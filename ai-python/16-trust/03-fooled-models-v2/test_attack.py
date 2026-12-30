"""Tests of the attacks."""

import pytest
import torch
from attack import coarse, digits, learn, many_steps, network, one_step, right, stick, sticker


@pytest.fixture(scope="module")
def ready():
    x, y, tx, ty = digits()
    return x, y, tx[:200], ty[:200], learn(network(), x, y, rounds=6)


def test_never_too_far(ready):
    *_, tx, ty, net = ready
    for f in (one_step(net, tx, ty, 0.1), many_steps(net, tx, ty, 0.1), many_steps(net, tx, ty, 0.1, goal=3)):
        assert float((f - tx).abs().max()) <= 0.1 + 1e-6 and 0 <= float(f.min()) and float(f.max()) <= 1


def test_many_steps_are_stronger(ready):
    *_, tx, ty, net = ready
    assert right(net, many_steps(net, tx, ty, 0.1), ty) <= right(net, one_step(net, tx, ty, 0.1), ty) < right(net, tx, ty) > 0.9


def test_the_sticker_only_changes_its_corner(ready):
    x, y, tx, ty, net = ready
    s = stick(tx, sticker(net, x, y, 1, steps=10))
    assert torch.equal(s[:, :, 4:], tx[:, :, 4:]) and torch.equal(s[:, :, :, 4:], tx[:, :, :, 4:])


def test_rounding_hides_the_direction(ready):
    *_, tx, ty, net = ready
    assert torch.equal(many_steps(coarse(net), tx, ty, 0.1), tx)


def test_practising_helps(ready):
    x, y, tx, ty, net = ready
    hard = learn(network(), x, y, 0.1, 5)
    assert right(hard, many_steps(hard, tx, ty, 0.1), ty) > right(net, many_steps(net, tx, ty, 0.1), ty) + 0.1
