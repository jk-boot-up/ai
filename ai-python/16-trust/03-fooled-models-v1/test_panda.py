"""Tests of the fooled model."""

import numpy as np
import pytest
from panda import Net, digits, fool, noise

X, Y, TX, TY = digits()


@pytest.fixture(scope="module")
def net():
    return Net().learn(X, Y, 25)


def test_the_direction_is_right():
    n, x, y, e = Net(8), TX[:1].copy(), TY[:1], 1e-6
    g = n.towards_wrong(x, y)[0]
    for i in (10, 20, 35):
        a, b = x.copy(), x.copy()
        a[0, i] += e
        b[0, i] -= e
        assert g[i] == pytest.approx((np.log(n.sure(b)[0, y[0]]) - np.log(n.sure(a)[0, y[0]])) / (2 * e), abs=1e-5)


def test_the_change_is_small(net):
    bad = fool(net, TX, TY, 0.1)
    assert np.abs(bad - TX).max() <= 0.1 + 1e-12 and bad.min() >= 0 and bad.max() <= 1


def test_on_purpose_is_much_worse_than_by_chance(net):
    assert net.right(TX, TY) > 0.93 and net.right(noise(TX, 0.1), TY) > net.right(fool(net, TX, TY, 0.1), TY) + 0.2


def test_practising_helps(net):
    hard = Net().learn(X, Y, 25, tricks=0.1)
    assert hard.right(fool(hard, TX, TY, 0.1), TY) > net.right(fool(net, TX, TY, 0.1), TY) + 0.1 and hard.right(TX, TY) > 0.93
