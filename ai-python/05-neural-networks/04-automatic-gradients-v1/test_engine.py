"""Tests of every rule, compared with trying it out."""

import random

import pytest
from demo import profit
from engine import Number, neuron


def slope_by_trying(f, values, i, tiny=1e-5):
    up, down = [v + tiny * (j == i) for j, v in enumerate(values)], [v - tiny * (j == i) for j, v in enumerate(values)]
    return (f(*map(Number, up)).value - f(*map(Number, down)).value) / (2 * tiny)


RULES = [lambda a, b: a + b, lambda a, b: a * b, lambda a, b: a - b, lambda a, b: a / b, lambda a, b: a**3 + 2 * b, lambda a, b: (a * b).tanh(), lambda a, b: 5 - a * a * b + b / 2, profit]


@pytest.mark.parametrize("rule", RULES)
@pytest.mark.parametrize("values", [(0.7, 1.3), (-0.4, 2.1)])
def test_every_rule(rule, values):
    a, b = map(Number, values)
    rule(a, b).backward()
    assert a.slope == pytest.approx(slope_by_trying(rule, values, 0), abs=1e-5)
    assert b.slope == pytest.approx(slope_by_trying(rule, values, 1), abs=1e-5)


def test_a_number_used_twice_gets_both_shares():
    x = Number(3)
    (x * x + x).backward()
    assert x.slope == 7


def test_asking_again_does_not_add_up():
    x = Number(2)
    y = x * 5
    y.backward()
    y.backward()
    assert x.slope == 5


def test_a_very_long_chain_does_not_break():
    x = y = Number(1)
    for _ in range(5000):
        y = y + 1
    y.backward()
    assert x.slope == 1 and y.value == 5001


def test_a_neuron():
    rng = random.Random(0)
    w = [Number(rng.random()) for _ in range(3)]
    out = neuron(w, [2.0, -1.0])
    out.backward()
    assert w[0].slope == pytest.approx(2 * w[2].slope) and w[1].slope == pytest.approx(-w[2].slope)
