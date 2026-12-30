"""Tests of the slopes and of the learning."""

import numpy as np
import pytest
from demo import switches, two_moons
from network import backward, by_trying, forward, learn, loss, start


@pytest.mark.parametrize("seed", range(4))
def test_the_blame_is_the_real_slope(seed):
    rng = np.random.default_rng(seed)
    X, y = rng.normal(size=(6, 3)), rng.integers(0, 2, (6, 1)).astype(float)
    params = start(3, 4, seed)
    for a, b in zip(backward(params, X, y), by_trying(params, X, y), strict=True):
        assert a == pytest.approx(b, abs=1e-7)


def test_a_small_step_against_the_slope_helps():
    X, y = two_moons(50, 0)
    params = start(2, 5)
    before = loss(params, X, y)
    assert learn(params, X, y, 1, rate=0.01)[0] < before


def test_the_two_switches_are_learned():
    X, y = switches()
    params = start(2, 3, seed=1)
    learn(params, X, y, 2000)
    assert np.array_equal(forward(params, X)[1] > 0.5, y > 0.5)


def test_the_bent_river_needs_hidden_neurons():
    X, y = two_moons(200, 0)
    marks = []
    for hidden in (1, 16):
        params = start(2, hidden)
        learn(params, X, y, 2000)
        marks.append(np.mean((forward(params, X)[1] > 0.5) == y))
    assert marks[1] > marks[0] + 0.05
