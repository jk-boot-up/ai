"""Tests of the straight way."""

import pytest
import torch
from straight import Judge, Painter, detour, digits, learn, noise, seen, walk

torch.set_num_threads(1)
X, Y, _, _ = digits()


class Known(torch.nn.Module):
    """Always goes towards the same picture."""

    def forward(self, z, t):
        return (torch.ones_like(z) - z) / (1 - t[:, None])


def test_a_straight_way_needs_only_one_step():
    z = noise(5)
    assert torch.allclose(walk(Known(), z, 1)[-1], torch.ones(5, 64), atol=1e-5)
    assert detour(walk(Known(), z, 10)) == pytest.approx(1, abs=1e-4)


def test_a_detour():
    a = torch.zeros(1, 64)
    b, c = a.clone(), a.clone()
    b[0, 0], c[0, 0], c[0, 1] = 1, 1, 1
    assert detour([a, b, c]) == pytest.approx(2**0.5)


def test_it_learns():
    net = Painter()
    learn(net, X, 100)
    clear, kinds = Judge(X, Y).report(seen(walk(net, noise(300), 20)[-1]))
    assert clear > 0.35 and kinds >= 8
