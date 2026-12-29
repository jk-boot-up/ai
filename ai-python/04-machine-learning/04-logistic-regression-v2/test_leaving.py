"""Tests of the library form."""

import numpy as np
import pytest
from leaving import customers, honesty, model, softmax


def test_softmax():
    p = softmax(np.array([[1.0, 2.0, 3.0], [1000.0, 0.0, 0.0]]))
    assert p.sum(axis=1) == pytest.approx([1, 1])
    assert p[1, 0] == pytest.approx(1) and p[0, 0] < p[0, 1] < p[0, 2]


def test_better_than_always_the_same_and_the_chances_are_honest():
    m = model().fit(*customers(2000, 1))
    X, y = customers(4000, 2)
    assert m.score(X, y) > np.bincount(y).max() / len(y) + 0.05
    chances = m.predict_proba(X)
    assert np.allclose(chances, softmax(m.decision_function(X)))
    for said, happened, n in honesty(chances[:, 2], y == 2):
        if n > 100:
            assert said == pytest.approx(happened, abs=0.08)


def test_honesty_counts_everybody():
    p = np.array([0.0, 0.1, 0.5, 0.99, 1.0])
    assert sum(n for *_, n in honesty(p, p > 0.4)) == 5
