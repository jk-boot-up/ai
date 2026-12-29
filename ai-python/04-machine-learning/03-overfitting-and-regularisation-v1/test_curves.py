"""Tests of the solver, the curves and the price for large numbers."""

import numpy as np
import pytest
from curves import best_calm, fit, mistake, powers, predict, solve
from demo import day


def test_powers():
    assert powers(np.array([2.0, 3.0]), 2).tolist() == [[1, 2, 4], [1, 3, 9]]


def test_solve_is_the_same_as_numpy():
    rng = np.random.default_rng(0)
    for k in (1, 2, 5, 9):
        A, b = rng.normal(size=(k, k)), rng.normal(size=k)
        assert np.allclose(solve(A, b), np.linalg.solve(A, b))
    assert np.allclose(solve(np.array([[0.0, 1], [1, 0]]), np.array([2.0, 3])), [3, 2])


def test_a_true_curve_is_found():
    x = np.linspace(-1, 1, 20)
    assert fit(x, 1 + 2 * x - 3 * x**3, 3) == pytest.approx([1, 2, 0, -3], abs=1e-9)


def test_more_bends_are_never_worse_on_known_points():
    x, y = day(12, 1)
    known = [mistake(fit(x, y, d), x, y) for d in (1, 2, 4, 8)]
    assert known == sorted(known, reverse=True)


def test_the_price_makes_the_numbers_smaller_and_new_points_better():
    x, y = day(12, 1)
    new = day(200, 2)
    wild, calm = fit(x, y, 9), fit(x, y, 9, 0.01)
    assert np.abs(calm[1:]).max() < np.abs(wild[1:]).max() / 10
    assert mistake(calm, *new) < mistake(wild, *new)


def test_a_huge_price_leaves_only_the_average():
    x, y = day(12, 1)
    assert predict(fit(x, y, 5, 1e9), x) == pytest.approx(np.full(12, y.mean()), abs=1e-3)


def test_choosing_uses_the_other_points():
    x, y = day(12, 1)
    assert best_calm(x, y, *day(12, 3), 9, [0.0, 0.001]) == 0.001
