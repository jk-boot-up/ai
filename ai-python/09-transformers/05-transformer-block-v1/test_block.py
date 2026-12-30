"""Tests of the brick, also against PyTorch."""

import numpy as np
import pytest
import torch
from block import Block, climb, norm, tower

X = np.random.default_rng(1).normal(size=(2, 5, 8))


def in_torch(b: Block, x: torch.Tensor, p: dict[str, torch.Tensor]) -> torch.Tensor:
    def tidy(v, g, s):
        return torch.nn.functional.layer_norm(v, (8,), p[g], p[s])
    z = tidy(x, "g1", "b1")
    q, k, v = ((z @ p[a]).view(2, 5, b.heads, -1).transpose(1, 2) for a in "QKV")
    x = x + torch.nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(2, 5, 8) @ p["O"]
    return x + (tidy(x, "g2", "b2") @ p["W1"] + p["c1"]).relu() @ p["W2"] + p["c2"]


def test_forward_and_backward_are_the_same_as_in_pytorch():
    b = Block(8, 2, np.random.default_rng(0))
    p = {k: torch.tensor(v, requires_grad=True) for k, v in b.p.items()}
    x = torch.tensor(X, requires_grad=True)
    theirs = in_torch(b, x, p)
    ours, kept = b.forward(X)
    assert ours == pytest.approx(theirs.detach().numpy())
    d = np.random.default_rng(2).normal(size=ours.shape)
    (theirs * torch.tensor(d)).sum().backward()
    dx, g = b.backward(d, kept)
    assert dx == pytest.approx(x.grad.numpy())
    assert set(g) == set(p) and all(g[k] == pytest.approx(p[k].grad.numpy()) for k in p)


def test_nobody_sees_the_future():
    b, Z = Block(8, 2, np.random.default_rng(0)), X.copy()
    Z[:, 3:] = 0
    assert b.forward(X)[0][:, :3] == pytest.approx(b.forward(Z)[0][:, :3])


def test_tidying():
    y, _ = norm(X * 50 + 7, np.ones(8), np.zeros(8))
    assert y.mean(-1) == pytest.approx(np.zeros((2, 5)), abs=1e-9) and y.std(-1) == pytest.approx(np.ones((2, 5)), abs=1e-3)


def test_the_shortcut_carries_messages_down():
    x = np.random.default_rng(0).normal(size=(1, 6, 32))
    assert climb(tower(12), x)[2] > 100 * climb(tower(12, shortcut=False, tidy=False), x)[2]
