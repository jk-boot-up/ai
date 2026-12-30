"""Tests of both parts, also against PyTorch."""

import numpy as np
import pytest
import torch
from demo import matches, season
from team import BatchNorm, Dropout, Net, layer_norm


def test_dropout_keeps_the_sum_and_does_nothing_in_the_exam():
    d = Dropout(0.3, np.random.default_rng(0))
    x = np.ones((2000, 50))
    assert d.forward(x, True).mean() == pytest.approx(1, abs=0.02)
    assert np.array_equal(d.forward(x, False), x)


def test_no_blame_for_those_at_home():
    d = Dropout(0.5, np.random.default_rng(0))
    out = d.forward(np.ones((1, 20)), True)
    assert np.array_equal(d.backward(np.ones((1, 20))) == 0, out == 0)


def test_the_norm_is_that_of_pytorch():
    x = np.random.default_rng(0).normal(3, 5, (16, 4))
    ours, theirs = BatchNorm(4), torch.nn.BatchNorm1d(4, dtype=torch.float64)
    t = torch.tensor(x, requires_grad=True)
    out = theirs(t)
    assert ours.forward(x, True) == pytest.approx(out.detach().numpy())
    weights = np.random.default_rng(1).normal(size=(16, 4))
    (out * torch.tensor(weights)).sum().backward()
    back, (loud, shift) = ours.backward(weights)
    assert back == pytest.approx(t.grad.numpy(), abs=1e-6)
    assert loud == pytest.approx(theirs.weight.grad.numpy()) and shift == pytest.approx(theirs.bias.grad.numpy())


def test_layer_norm_is_that_of_pytorch():
    x = np.random.default_rng(0).normal(size=(3, 6))
    assert layer_norm(x) == pytest.approx(torch.nn.functional.layer_norm(torch.tensor(x), (6,)).numpy())


def test_a_single_example_works_in_the_exam():
    net = season(Net(20, 16, 0.2, norm=True), *matches(200, 0), 50)
    assert net.forward(np.zeros((1, 20))).shape == (1, 1)


def test_the_norm_forgives_a_bad_start():
    data, new = matches(2000, 2), matches(2000, 3)
    plain, norm = (season(Net(20, 32, norm=n, start=0.01), *data, 300) for n in (False, True))
    assert norm.right(*new) > plain.right(*new) + 0.1
