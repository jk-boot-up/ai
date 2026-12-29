"""Tests of the street, also against the exact solver of the library."""

import numpy as np
import pytest
from demo import ring, villages
from sklearn.svm import SVC
from street import Street, lift


@pytest.mark.parametrize("seed", [1, 3])
def test_nearly_the_same_street_as_the_exact_solver(seed):
    X, y = villages(40, seed)
    ours = Street(100).fit(X, y)
    exact = SVC(kernel="linear", C=100 / 40).fit(X, y)
    assert ours.width == pytest.approx(2 / np.linalg.norm(exact.coef_), rel=0.05)
    theirs = Street(100, exact.coef_[0], float(exact.intercept_[0]))
    assert ours.cost(X, y) == pytest.approx(theirs.cost(X, y), rel=0.05)


def test_two_houses_by_hand():
    X, y = np.array([[0.0, 0.0], [4.0, 0.0]]), np.array([-1, 1])
    street = Street(100).fit(X, y)
    assert street.width == pytest.approx(4, rel=0.02)
    assert street.side(np.array([[2.0, 5.0]]))[0] == pytest.approx(0, abs=0.05)


def test_the_houses_at_the_edge_belong_to_both_villages():
    X, y = villages(40, 3)
    edge = Street(100).fit(X, y).at_the_edge(X, y)
    assert set(y[edge]) == {-1, 1} and len(edge) < 12


def test_lifting_solves_the_ring():
    X, y = ring(100, 1)
    assert np.mean(np.sign(Street(100).fit(X, y).side(X)) == y) < 0.8
    assert np.mean(np.sign(Street(100).fit(lift(X), y).side(lift(X))) == y) == 1
