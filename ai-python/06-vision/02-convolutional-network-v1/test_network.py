"""Tests of each layer, also against PyTorch."""

import numpy as np
import pytest
import torch
from network import Net, Strongest, Windows, moved_digits, with_windows, without_windows


def test_windows_are_those_of_pytorch():
    rng = np.random.default_rng(0)
    x, layer = rng.normal(size=(4, 2, 9, 7)), Windows(2, 3, 3, rng)
    t, W = torch.tensor(x, requires_grad=True), torch.tensor(layer.W, requires_grad=True)
    out = torch.nn.functional.conv2d(t, W)
    assert layer.forward(x) == pytest.approx(out.detach().numpy())
    blame = rng.normal(size=out.shape)
    (out * torch.tensor(blame)).sum().backward()
    assert layer.backward(blame) == pytest.approx(t.grad.numpy())
    assert layer.dW == pytest.approx(W.grad.numpy())


def test_strongest_is_that_of_pytorch():
    x = np.random.default_rng(1).normal(size=(2, 3, 7, 6))
    t, layer = torch.tensor(x, requires_grad=True), Strongest()
    out = torch.nn.functional.max_pool2d(t, 2)
    assert np.array_equal(layer.forward(x), out.detach().numpy())
    out.sum().backward()
    assert np.array_equal(layer.backward(np.ones(out.shape)), t.grad.numpy())


def test_the_slopes_by_trying():
    X, y, *_ = moved_digits()
    net = with_windows()
    net.backward(X[:8], y[:8])
    for la in (net.layers[0], net.layers[3], net.layers[-1]):
        slope, i = la.dW.copy(), np.unravel_index(np.abs(la.dW).argmax(), la.dW.shape)
        la.W[i] += 1e-6
        up = net.backward(X[:8], y[:8])
        la.W[i] -= 2e-6
        down = net.backward(X[:8], y[:8])
        la.W[i] += 1e-6
        assert slope[i] == pytest.approx((up - down) / 2e-6, rel=1e-3)


def test_windows_win():
    X, y, X_new, y_new = moved_digits()
    marks = []
    for net in (with_windows(), without_windows()):
        assert isinstance(net, Net)
        net.fit(X, y, 12)
        marks.append(net.right(X_new, y_new))
    assert marks[0] > marks[1] + 0.05 and marks[0] > 0.75
