"""Tests of the graph network."""

import numpy as np
import pytest
from friends import GraphNet, ask_a_few, listening, school, spread


def test_friendship_goes_both_ways():
    A, _, _ = school()
    assert np.array_equal(A, A.T) and np.trace(A) == 0


def test_listening():
    S = listening(np.array([[0, 1.0], [1, 0]]))
    assert S == pytest.approx(np.full((2, 2), 0.5))


def test_the_slopes_by_trying():
    A, X, y = school(30)
    known = ask_a_few(y, 3)
    net = GraphNet(listening(A), hidden=5).fit(X, y, known, rounds=5)

    def loss():
        return -np.log(net.forward(X)[np.arange(30), y])[known].mean()
    for w, s in zip(net.W, net.slopes(X, y, known), strict=True):
        i = np.unravel_index(np.abs(s).argmax(), s.shape)
        w[i] += 1e-6
        up = loss()
        w[i] -= 2e-6
        down = loss()
        w[i] += 1e-6
        assert s[i] == pytest.approx((up - down) / 2e-6, rel=1e-3)


def test_the_order_of_the_pupils_does_not_matter():
    A, X, y = school(30)
    net = GraphNet(listening(A)).fit(X, y, ask_a_few(y), rounds=20)
    p, mix = net.forward(X), np.random.default_rng(0).permutation(30)
    net.S = net.S[mix][:, mix]
    assert net.forward(X[mix]) == pytest.approx(p[mix])


def test_the_hidden_answers_are_not_used():
    A, X, y = school(60)
    known = ask_a_few(y)
    lied = np.where(known, y, 0)
    a, b = (GraphNet(listening(A)).fit(X, t, known, rounds=20).forward(X) for t in (y, lied))
    assert np.array_equal(a, b)


def test_too_much_listening_makes_everybody_alike():
    A, X, _ = school()
    assert spread(X, listening(A), 20) < spread(X, listening(A), 1) < 1
