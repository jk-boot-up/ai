"""Tests of the fog."""

import numpy as np
import pytest
from fog import clear_up, distance, fog, guess, levels, spiral

X = spiral()


def test_the_guess():
    two = np.array([[0.0, 0.0], [2.0, 0.0]])
    assert guess(np.array([[1.0, 5.0]]), 1.0, two)[0].tolist() == [1, 0]
    assert guess(np.array([[0.1, 0.0]]), 0.1, two)[0] == pytest.approx([0, 0])
    near = np.exp(-0.5 * 0.25), np.exp(-0.5 * 2.25)
    assert guess(np.array([[0.5, 0.0]]), 1.0, two)[0, 0] == pytest.approx(2 * near[1] / sum(near))


def test_the_levels():
    v = levels(10)
    assert len(v) == 11 and v[0] == pytest.approx(3) and v[-1] == 0 and (np.diff(v) < 0).all()


def test_fog():
    z = fog(X, 0.5, np.random.default_rng(0))
    assert (z - X).std() == pytest.approx(0.5, abs=0.05)


@pytest.mark.parametrize("fresh", [False, True])
def test_the_pattern_comes_back(fresh):
    z = 3 * np.random.default_rng(3).normal(size=(200, 2))
    end = clear_up(z, X, 30, np.random.default_rng(4) if fresh else None)[-1]
    assert distance(end, X) < 0.05 < distance(z, X)
