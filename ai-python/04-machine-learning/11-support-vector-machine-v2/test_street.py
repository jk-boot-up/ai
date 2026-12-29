"""Tests of the library form."""

import numpy as np
import pytest
from sklearn.svm import SVC
from street import by_hand, moons, nearness, search


def test_nearness():
    a = np.array([[0.0, 0.0], [3.0, 4.0]])
    k = nearness(a, a, 0.1)
    assert k[0, 0] == k[1, 1] == 1 and k[0, 1] == k[1, 0] == pytest.approx(np.exp(-2.5))


def test_by_hand_is_what_the_library_does():
    X, y = moons(120, 1)
    model = SVC(gamma=0.7, C=3).fit(X, y)
    new, _ = moons(50, 2)
    assert by_hand(model, new) == pytest.approx(model.decision_function(new))


def test_bent_beats_straight():
    X, y = moons(300, 1)
    new, truth = moons(1000, 2)
    assert SVC().fit(X, y).score(new, truth) > SVC(kernel="linear").fit(X, y).score(new, truth) + 0.04


def test_a_huge_gamma_learns_by_heart():
    X, y = moons(200, 1)
    model = SVC(gamma=10_000).fit(X, y)
    assert model.score(X, y) == 1 and model.score(*moons(500, 2)) < 0.8


def test_the_search_finds_something_good():
    assert search(*moons(200, 1)).score(*moons(1000, 2)) > 0.9
