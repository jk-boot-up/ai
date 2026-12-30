"""Tests of the diary, also against PyTorch."""

import numpy as np
import pytest
import torch
from diary import Diary, Plain, learn, notes


@pytest.mark.parametrize("kind", [Diary, Plain])
def test_the_slopes_by_trying(kind):
    net, (X, y) = kind(size=4), notes(6, 5, 0)

    def loss():
        p = net.read(X)
        return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
    for p, s in zip(net.params(), net.slopes(X, y)[0], strict=True):
        i = np.unravel_index(np.abs(s).argmax(), s.shape)
        p[i] += 1e-6
        up = loss()
        p[i] -= 2e-6
        down = loss()
        p[i] += 1e-6
        assert s[i] == pytest.approx((up - down) / 2e-6, rel=1e-3)


def test_the_same_as_pytorch():
    net, (X, _) = Diary(size=3), notes(2, 6, 0)
    other = torch.nn.LSTM(2, 3, batch_first=True, dtype=torch.float64)
    order = [1, 0, 3, 2]                                 # PyTorch keeps its doors in another order: write, keep, new, say
    W = np.concatenate([np.split(net.W, 4, axis=1)[i] for i in order], axis=1)
    b = np.concatenate([np.split(net.b, 4)[i] for i in order])
    with torch.no_grad():
        other.weight_ih_l0.copy_(torch.tensor(W[:2].T))
        other.weight_hh_l0.copy_(torch.tensor(W[2:].T))
        other.bias_ih_l0.copy_(torch.tensor(b))
        other.bias_hh_l0.zero_()
        h = other(torch.tensor(X))[1][0][0]
    net.read(X)
    assert net.h == pytest.approx(h.numpy())


def test_the_diary_remembers():
    assert learn(Diary(), 30, 300) > 0.95
