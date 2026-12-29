"""Tests of the library form."""

import numpy as np
from mixture import best_number, compare, geyser, mixture, strange, stripes


def test_two_kinds_are_found():
    X, long = geyser()
    marks = best_number(X, 4)
    assert min(marks, key=marks.get) == 2
    model = mixture(X, 2)
    said = model.predict(X) == model.means_[:, 0].argmax()
    assert np.mean(said == long) > 0.98


def test_slanted_clouds_need_a_mixture():
    hard, soft = compare(*stripes(), 3)
    assert soft > 0.9 > 0.6 > hard


def test_strange_values():
    X, _ = geyser()
    model = mixture(X, 2)
    assert strange(model, X, np.array([[2.0, 100.0], [4.3, 80.0]])).tolist() == [True, False]
    assert np.mean(strange(model, X, X)) <= 0.011
