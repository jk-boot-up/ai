"""Tests of the layers and of the networks built by hand."""

import numpy as np
import pytest
from demo import SWITCHES, water
from network import Layer, imitate, one_but_not_both, random_network, relu, same


def test_a_layer_by_hand():
    layer = Layer(np.array([[1.0, 2.0], [3.0, -4.0]]), np.array([0.5, 0.0]), relu)
    assert layer(np.array([1.0, 1.0])).tolist() == [4.5, 0]


def test_the_two_switches():
    assert one_but_not_both()(SWITCHES).ravel().tolist() == [0, 1, 1, 0]


def test_a_batch_gives_the_same_as_one_by_one():
    net = random_network([3, 7, 2], relu)
    X = np.random.default_rng(0).normal(size=(5, 3))
    assert np.allclose(net(X), np.array([net(x) for x in X]))


def test_without_a_bend_everything_is_one_line():
    net = random_network([2, 9, 9, 1], same)
    a, b = np.array([1.0, 2.0]), np.array([-3.0, 0.5])
    assert net((a + b) / 2) == pytest.approx((net(a) + net(b)) / 2)


def test_more_neurons_follow_the_curve_better():
    t = np.linspace(0, 0.9999, 1000)
    wrong = [np.abs(imitate(water, s)(t[:, None]).ravel() - water(t)).mean() for s in (4, 16, 64)]
    assert wrong[0] > wrong[1] > wrong[2] and wrong[2] < 0.02


def test_the_size_by_hand():
    assert random_network([3, 4, 2], relu).size == 3 * 4 + 4 + 4 * 2 + 2
