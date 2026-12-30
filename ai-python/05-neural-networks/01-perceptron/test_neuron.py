"""Tests of the neuron."""

import random

import pytest
from demo import CORNERS, WALKS
from neuron import Neuron


def test_the_total_by_hand():
    n = Neuron(2, [2.0, -1.0], 0.5)
    assert n.total((3, 4)) == 2.5 and n((3, 4)) == 1 and n((0, 1)) == 0


def test_a_right_answer_changes_nothing():
    n = Neuron(2, [1.0, 1.0], -1.5)
    assert not n.correct((1, 1), 1) and n.weights == [1, 1]


def test_a_wrong_answer_moves_towards_the_truth():
    n = Neuron(2)
    before = n.total((1, 2))
    n.correct((1, 2), 1)
    assert n.total((1, 2)) > before


def test_it_learns_the_walks():
    n = Neuron(3)
    assert n.learn(WALKS)[-1] == 0 and all(n(x) == t for x, t in WALKS)


@pytest.mark.parametrize("seed", range(5))
def test_it_always_learns_what_a_line_can_separate(seed):
    rng = random.Random(seed)
    points = [(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(60)]
    examples = [(p, int(2 * p[0] - p[1] > 0.1)) for p in points if abs(2 * p[0] - p[1] - 0.1) > 0.1]
    assert Neuron(2).learn(examples, 5000)[-1] == 0


def test_one_but_not_both_is_impossible():
    assert Neuron(2).learn([(c, int(c[0] != c[1])) for c in CORNERS], 500)[-1] > 0
