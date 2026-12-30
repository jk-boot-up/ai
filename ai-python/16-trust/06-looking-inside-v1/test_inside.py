"""Tests of the look inside."""

import numpy as np
import pytest
from inside import Net, digits, draw, hidden_share, loudest, probe, push, specialist

X, Y, TX, TY = digits()


@pytest.fixture(scope="module")
def net():
    return Net().learn(X, Y, 40)


def test_it_learns(net):
    assert net.right(TX, TY) > 0.93 and net.right(TX, TY, list(range(24))) < 0.2


def test_the_loudest_really_are(net):
    h = net.units(X)[:, 3]
    assert h[loudest(net, X, 3, 5)].min() >= np.sort(h)[-5]


def test_a_specialist_exists_and_is_missed(net):
    u, d, share = specialist(net, X, Y)
    assert share > 0.7 and max(hidden_share(net, TX, TY, u).values()) > 0


def test_knowledge_nobody_asked_for(net):
    fresh = Net(seed=3)
    assert probe(net.units(X), Y % 2 == 0, net.units(TX), TY % 2 == 0) > probe(fresh.units(X), Y % 2 == 0, fresh.units(TX), TY % 2 == 0)


def test_pushing_changes_the_answer(net):
    ones = TX[TY == 1]
    assert (push(net, ones, 7, 1, 0) == net.points(ones).argmax(1)).all() and (push(net, ones, 7, 1, 20) == 7).mean() > 0.9


def test_drawing():
    assert len(draw(np.linspace(-1, 1, 64))) == 8 and draw(np.linspace(-1, 1, 64))[0] == "--------"
