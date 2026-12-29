"""Tests of the library form."""

import numpy as np
from fruit import best_model, crowded, digits, distances_needed


def test_digits_are_read_well():
    X, X_new, y, y_new = digits()
    model = best_model(X, y)
    assert model.score(X_new, y_new) > 0.97
    assert model.best_params_["kneighborsclassifier__n_neighbors"] < 25


def test_the_tree_saves_work():
    rng = np.random.default_rng(0)
    assert distances_needed(rng.random((20_000, 2)), rng.random((50, 2))) < 500


def test_many_dimensions_make_everything_equally_far():
    values = [crowded(d) for d in (2, 20, 500)]
    assert values == sorted(values) and values[0] < 0.1 and values[2] > 0.7
