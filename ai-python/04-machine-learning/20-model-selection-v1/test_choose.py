"""Tests of the folds, the choice and the comparison."""

import numpy as np
import pytest
from choose import by_chance, choose, dice, exams, folds, honest, neighbours
from demo import dishes
from sklearn.neighbors import KNeighborsClassifier


def test_every_example_is_in_exactly_one_pile():
    piles = folds(23, 5, np.random.default_rng(0))
    assert sorted(np.concatenate(piles).tolist()) == list(range(23))
    assert {len(p) for p in piles} == {4, 5}


def test_the_model_never_sees_the_exam():
    def spy(X, y, new):
        assert not set(X[:, 0]) & set(new[:, 0])
        return np.zeros(len(new))
    exams(spy, np.arange(20.0)[:, None], np.zeros(20), folds(20, 4, np.random.default_rng(0)))


def test_the_neighbours_are_right():
    X, y = dishes()
    new, _ = dishes(200, 1)
    assert np.array_equal(neighbours(5)(X, y, new), KNeighborsClassifier(5).fit(X, y).predict(new))


def test_the_best_die_flatters_and_the_honest_exam_does_not():
    X, y = dishes(120, 5)
    cooks = {str(s): dice(s) for s in range(60)}
    assert choose(cooks, X, y, 5, np.random.default_rng(0))[1] > 0.56
    assert honest(cooks, X, y, 5, np.random.default_rng(0)) == pytest.approx(0.5, abs=0.1)


def test_luck():
    rng = np.random.default_rng(0)
    a = np.ones(50, dtype=bool)
    assert by_chance(a, a, rng) == 1 and by_chance(a, ~a, rng) < 0.001
