"""Tests of the library form."""

import pytest
import torch
from engine import Doubt, climb, profit, second_slope, slopes


def test_the_slopes_by_hand():
    price, lemons = slopes(profit, 2.0, 3.0)
    assert price.item() == pytest.approx(21) and lemons.item() == pytest.approx(-5.2)


def test_pytorch_can_check_itself():
    inputs = tuple(torch.rand(4, dtype=torch.float64, requires_grad=True) for _ in range(2))
    assert torch.autograd.gradcheck(profit, inputs)


def test_many_at_once_are_the_same_as_one_by_one():
    together = slopes(profit, [1.0, 2.0, 3.0], [1.0, 1.0, 1.0])[0]
    assert together.tolist() == pytest.approx([slopes(profit, v, 1.0)[0].item() for v in (1.0, 2.0, 3.0)])


def test_climbing_helps():
    assert climb(2.0, 3.0, 300)[2] > climb(2.0, 3.0, 10)[2] > profit(torch.tensor(2.0), torch.tensor(3.0)).item()


def test_the_slope_of_the_slope():
    assert second_slope(lambda v: v**4, 1.0) == pytest.approx((4, 12))


def test_our_own_rule():
    z = torch.tensor([0.4, 1.6], requires_grad=True)
    out = Doubt.apply(z)
    out.sum().backward()
    assert out.tolist() == [0, 2] and z.grad.tolist() == [1, 1]
