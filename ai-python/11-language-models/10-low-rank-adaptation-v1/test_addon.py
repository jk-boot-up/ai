"""Tests of the add-on."""

import copy

import numpy as np
import pytest
from addon import Net, changed_teacher, error, learn, rows

X = rows(150, 0)


def test_a_new_addon_changes_nothing_and_the_large_tables_stay():
    n = Net()
    before, W = n.forward(X), [w.copy() for w in n.W]
    n.attach(3)
    assert n.forward(X) == pytest.approx(before)
    learn(n, X, np.zeros((150, 10)), 3)
    assert all((a == b).all() for a, b in zip(W, n.W, strict=True)) and not np.allclose(n.forward(X), before)


def test_the_slopes():
    n, y = Net(), np.ones((150, 10))
    _, g = n.slopes(X, y)
    for W, d in zip(n.W, g, strict=True):
        old = W[2, 3]
        W[2, 3] = old + 1e-6
        up = n.slopes(X, y)[0]
        W[2, 3] = old - 1e-6
        down = n.slopes(X, y)[0]
        W[2, 3] = old
        assert d[2, 3] == pytest.approx((up - down) / 2e-6, rel=1e-4)


def test_melting():
    n = Net()
    n.attach(2)
    learn(n, X, np.ones((150, 10)), 5)
    before = n.forward(X)
    n.melt()
    assert n.addon is None and n.forward(X) == pytest.approx(before)


def test_with_few_examples_the_addon_is_better_than_changing_everything():
    old = Net(seed=5)
    new, y = changed_teacher(old, 2), None
    y = new.forward(X)
    a, b = copy.deepcopy(old), copy.deepcopy(old)
    b.attach(2)
    learn(a, X, y)
    learn(b, X, y)
    assert error(b, new) < error(a, new)
