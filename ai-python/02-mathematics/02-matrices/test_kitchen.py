"""Tests of the products, the turned matrix and the way back."""

import numpy as np
import pytest
from kitchen import identity, times, times_vector, turned, undo_two_by_two


def test_the_example():
    assert times_vector([[200, 100], [3, 5]], [2, 1]) == [500, 11]


def test_the_same_as_numpy():
    rng = np.random.default_rng(0)
    a, b = rng.normal(size=(4, 3)), rng.normal(size=(3, 5))
    assert np.allclose(times(a.tolist(), b.tolist()), a @ b)
    assert np.allclose(times_vector(a.tolist(), b[:, 0].tolist()), a @ b[:, 0])


def test_shapes_that_do_not_fit_are_refused():
    with pytest.raises(ValueError):
        times([[1, 2, 3]], [[1], [2]])
    with pytest.raises(ValueError):
        times_vector([[1, 2]], [1, 2, 3])


def test_the_order_matters():
    a, b = [[1, 1], [0, 1]], [[1, 0], [1, 1]]
    assert times(a, b) != times(b, a)


def test_turned_twice_is_the_same():
    a = [[1, 2, 3], [4, 5, 6]]
    assert turned(a) == [[1, 4], [2, 5], [3, 6]]
    assert turned(turned(a)) == a


def test_the_identity_changes_nothing():
    a = [[2.0, 7.0], [1.0, 8.0]]
    assert times(a, identity(2)) == a == times(identity(2), a)


def test_undone():
    a = [[200.0, 100.0], [3.0, 5.0]]
    assert np.allclose(times(undo_two_by_two(a), a), np.eye(2))
    with pytest.raises(ValueError):
        undo_two_by_two([[1, 2], [2, 4]])
