"""Tests of teacher and pupil."""

import numpy as np
import pytest
from pupil import Net, hard, learn, pictures, right, slopes, softmax

X, Y, TX, TY = pictures()


def test_warmth():
    z = np.array([[4.0, 2.0, 0.0]])
    assert softmax(z, 1)[0, 0] > softmax(z, 5)[0, 0] > 1 / 3 and softmax(z, 3).sum() == pytest.approx(1)


def test_the_slopes():
    net, want = Net(5), softmax(np.random.default_rng(1).normal(size=(20, 10)))
    _, g = slopes(net, X[:20], want, 2.0)
    for k, at in ((0, (20, 3)), (1, (2,)), (2, (4, 7)), (3, (9,))):
        old = net.p[k][at]
        net.p[k][at] = old + 1e-6
        up = slopes(net, X[:20], want, 2.0)[0]
        net.p[k][at] = old - 1e-6
        down = slopes(net, X[:20], want, 2.0)[0]
        net.p[k][at] = old
        assert g[k][at] == pytest.approx(4 * (up - down) / 2e-6, abs=1e-5)


def test_the_teacher_helps():
    soft = softmax(learn(Net(128), X, hard(Y), steps=800).forward(X), 4)
    alone, taught = learn(Net(12), X[:60], hard(Y[:60]), steps=800), learn(Net(12), X, soft, 4, 800)
    assert right(taught, TX, TY) > right(alone, TX, TY) + 0.03
