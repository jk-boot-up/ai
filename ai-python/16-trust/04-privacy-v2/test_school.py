"""Tests of the school."""

import pytest
import torch
from school import learn, learn_privately, people, right, spy

pytestmark = pytest.mark.filterwarnings("ignore:Secure RNG", "ignore:Full backward hook")      # here, everything has to be repeatable


@pytest.fixture(scope="module")
def p():
    return people(300)


def test_the_usual_way_remembers_everybody(p):
    x, y, ox, oy, tx, ty = p
    net = learn(x, y)
    assert right(net, x, y) > 0.99 and spy(net, (x, y), (ox, oy)) > 0.55


def test_noise_protects(p):
    x, y, ox, oy, tx, ty = p
    (_, a), (net, b) = learn_privately(x, y, 0.7, 3), learn_privately(x, y, 3.0, 3)
    assert b < a and abs(spy(net, (x, y), (ox, oy)) - 0.5) < 0.06


def test_a_spy_without_a_clue(p):
    x, y, *_ = p
    assert spy(torch.nn.Linear(64, 10), (x, y), (x, y)) == pytest.approx(0.5)
