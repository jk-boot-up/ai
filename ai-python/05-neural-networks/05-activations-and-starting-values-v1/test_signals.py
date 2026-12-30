"""Tests of the bends, the journey and the learning."""

import numpy as np
import pytest
from demo import rings
from signals import BENDS, good_size, journey, learn


@pytest.mark.parametrize("name", BENDS)
def test_the_slopes_by_trying(name):
    f, slope = BENDS[name]
    z = np.array([-2.0, -0.5, 0.3, 1.7])
    assert slope(z, f(z)) == pytest.approx((f(z + 1e-6) - f(z - 1e-6)) / 2e-6, abs=1e-5)


def test_good_weights_keep_the_signal_alive():
    there, back = journey("relu", good_size("relu", 200))
    assert 0.2 < there[-1] < 3 and 0.2 < back[0] < 3


def test_small_weights_kill_it_and_large_ones_blow_it_up():
    assert journey("relu", 0.02)[0][-1] < 1e-6
    assert journey("relu", 0.3)[0][-1] > 1e6


def test_sigmoid_loses_the_blame():
    _, back = journey("sigmoid", good_size("sigmoid", 200))
    assert back[0] < 1e-6


def test_zeros_never_learn_and_good_values_do():
    X, y = rings()
    assert learn("tanh", 0.0, X, y)[-1] == pytest.approx(np.log(2), abs=0.01)
    assert learn("relu", None, X, y)[-1] < 0.2
