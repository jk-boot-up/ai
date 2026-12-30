"""Tests of the fog."""

import pytest
import torch
from fog import Judge, Painter, digits, learn, paint, share

torch.set_num_threads(1)
X, Y, _, _ = digits()


def test_the_shares():
    a, b = share(torch.linspace(0, 1, 5))
    assert (a**2 + b**2).flatten().tolist() == pytest.approx([1] * 5) and a[0] == 1 and b[-1] == pytest.approx(1)


def test_the_same_fog_gives_the_same_picture():
    net = Painter()
    a, b = paint(net, 4, 5, 7), paint(net, 4, 5, 7)
    assert len(a) == 5 and torch.equal(a[-1], b[-1])


def test_it_learns_to_paint():
    net = Painter()
    h = learn(net, X, 100)
    clear, kinds = Judge(X, Y).report(paint(net, 300, 25)[-1])
    assert h[-1] < 0.6 * h[0] and clear > 0.4 and kinds >= 8
