"""Tests of every part of the training."""

import numpy as np
import pytest
from training import Net, digits, handfuls, shares, train


def test_shares_add_up_and_survive_huge_marks():
    p = shares(np.array([[1000.0, 1000.0, 0.0], [1.0, 2.0, 3.0]]))
    assert p.sum(axis=1) == pytest.approx([1, 1]) and p[0].tolist() == pytest.approx([0.5, 0.5, 0])


def test_every_card_is_dealt_once():
    parts = list(handfuls(103, 10, np.random.default_rng(0)))
    assert sorted(np.concatenate(parts).tolist()) == list(range(103)) and len(parts[-1]) == 3


def test_the_slopes_by_trying():
    X, y, *_ = digits()
    net = Net(hidden=6)
    X, y = X[:20], y[:20]
    for p, s in zip(net.params, net.backward(X, y), strict=True):
        i = np.unravel_index(np.abs(s).argmax(), s.shape)
        old = p[i]
        p[i] = old + 1e-6
        up = net.loss(X, y)
        p[i] = old - 1e-6
        down = net.loss(X, y)
        p[i] = old
        assert s[i] == pytest.approx((up - down) / 2e-6, rel=1e-3)


def test_it_stops_in_time_and_keeps_the_best():
    X, y, Xw, yw, *_ = digits()
    net = Net()
    report = train(net, X[:100], y[:100], Xw, yw, rounds=300, patience=5)
    assert len(report.watched) == report.best_round + 6
    assert net.loss(Xw, yw) == pytest.approx(min(report.watched))


def test_it_learns_to_read():
    X, y, Xw, yw, Xe, ye = digits()
    net = Net()
    train(net, X, y, Xw, yw, rounds=30)
    assert net.right(Xe, ye) > 0.93
