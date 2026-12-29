"""Tests of the library form."""

import numpy as np
from shadow import cleaned, digits, needed, reading, rebuilt


def test_more_numbers_show_more():
    X, _ = digits()
    assert needed(X, 0.5) < needed(X, 0.8) < needed(X, 0.95) < 64


def test_everything_comes_back_with_all_numbers():
    X, _ = digits()
    assert np.allclose(rebuilt(X, 64), X, atol=1e-6)
    assert np.abs(rebuilt(X, 10) - X).mean() > np.abs(rebuilt(X, 30) - X).mean()


def test_twenty_numbers_are_nearly_enough_to_read():
    X, y = digits()
    assert reading(X, y, 20) > 0.85 > 0.7 > reading(X, y, 2)


def test_noise_gets_less():
    X, _ = digits()
    before, after = cleaned(X, 4, 15)
    assert after < 0.75 * before
