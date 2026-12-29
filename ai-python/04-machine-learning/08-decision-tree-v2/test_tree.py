"""Tests of the library form."""

import numpy as np
import pytest
from sklearn.tree import DecisionTreeClassifier
from tree import as_text, best_cut, cut_back, days


def test_our_cut_is_the_cut_of_the_library():
    X, y = days(400, 0)
    for column in range(3):
        stump = DecisionTreeClassifier(max_depth=1).fit(X[:, [column]], y)
        place, mixed = best_cut(X[:, column], y)
        assert place == pytest.approx(stump.tree_.threshold[0], abs=1e-6)
        n = stump.tree_.weighted_n_node_samples
        assert mixed == pytest.approx((stump.tree_.impurity[1:] * n[1:]).sum() / n[0])


def test_cutting_back_helps_on_new_days():
    X, y = days(600, 1)
    new = days(3000, 2)
    full, small = DecisionTreeClassifier(random_state=0).fit(X, y), cut_back(X, y).best_estimator_
    assert full.score(X, y) == 1
    assert small.get_n_leaves() < full.get_n_leaves() / 3
    assert small.score(*new) > full.score(*new)


def test_the_text_names_the_columns():
    X, y = days(200, 3)
    text = "\n".join(as_text(DecisionTreeClassifier(max_depth=2).fit(X, y)))
    assert "class: True" in text and any(name in text for name in ("rain", "wind", "temperature"))


def test_surprises():
    assert np.mean(days(5000, 1)[1]) == pytest.approx(0.39, abs=0.08)
