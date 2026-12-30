"""Tests of attention, also against PyTorch."""

import numpy as np
import pytest
import torch
from library import Copier, attend


def test_the_same_as_pytorch():
    rng = np.random.default_rng(0)
    q, k, v = rng.normal(size=(2, 4)), rng.normal(size=(5, 4)), rng.normal(size=(5, 3))
    theirs = torch.nn.functional.scaled_dot_product_attention(*(torch.tensor(t)[None] for t in (q, k, v)))[0]
    assert attend(q, k, v)[0] == pytest.approx(theirs.numpy())


def test_shares():
    mix, s = attend(np.array([9.0, 0]), np.eye(2), np.array([[10.0], [20]]), sharp=100)
    assert s.sum() == pytest.approx(1) and mix[0] == pytest.approx(10)


def test_the_slopes_by_trying():
    net, row = Copier(3, 4, 5), np.array([1, 3, 0])
    for n, s in net.slopes(row, 1).items():
        i = np.unravel_index(np.abs(s).argmax(), s.shape)
        net.p[n][i] += 1e-6
        up = -np.log(net.forward(row, 1)[0][3])
        net.p[n][i] -= 2e-6
        down = -np.log(net.forward(row, 1)[0][3])
        net.p[n][i] += 1e-6
        assert s[i] == pytest.approx((up - down) / 2e-6, rel=1e-3)


def test_it_learns_to_look():
    net = Copier(5, 3)
    net.fit(5000)
    row = np.array([0, 1, 2, 0, 1])
    assert net.right(200) > 0.95 and net.forward(row, 2)[1].argmax() == 2
