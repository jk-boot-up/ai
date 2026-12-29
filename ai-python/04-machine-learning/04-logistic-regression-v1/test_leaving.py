"""Tests of the curve, the slope and the learning."""

import math

import pytest
from demo import customers
from leaving import Leaving, squash


def test_squash():
    assert squash(0) == 0.5
    assert squash(3) + squash(-3) == pytest.approx(1)
    assert squash(1000) == 1 and squash(-1000) == 0
    assert squash(math.log(3)) == pytest.approx(0.75)


def test_the_slope_is_right():
    known, left = customers(30, 0)
    model = Leaving([0.3, -0.2], 0.1)
    step = 1e-6
    by_hand = sum((model.chance(c) - t) * c[0] for c, t in zip(known, left, strict=True)) / 30
    measured = (Leaving([0.3 + step, -0.2], 0.1).loss(known, left) - Leaving([0.3 - step, -0.2], 0.1).loss(known, left)) / (2 * step)
    assert by_hand == pytest.approx(measured, abs=1e-6)


def test_the_loss_falls_and_the_true_numbers_are_found():
    model = Leaving().learn(*customers(1500, 1), rate=0.1, steps=1500)
    assert all(b <= a + 1e-12 for a, b in zip(model.losses, model.losses[1:], strict=False))
    assert model.weights == pytest.approx([1.0, -0.5], abs=0.2)


def test_the_first_surprise_is_that_of_a_coin():
    assert Leaving().learn(*customers(20, 1), steps=1).losses[0] == pytest.approx(math.log(2))


def test_better_than_always_the_same():
    model = Leaving().learn(*customers(300, 1), rate=0.1, steps=1500)
    new, truth = customers(1000, 2)
    assert model.right(new, truth) > max(sum(truth), len(truth) - sum(truth)) / len(truth) + 0.1
