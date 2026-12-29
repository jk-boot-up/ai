"""Tests of the library form."""

import numpy as np
from boost import between, boosting, filled, rentals


def test_holes_are_made_and_filled():
    X, _ = rentals(1000, 1)
    assert 0.06 < np.isnan(X[:, 1]).mean() < 0.14
    assert not np.isnan(filled(X)).any()


def test_it_works_with_holes_and_beats_the_average():
    X, y = rentals(1000, 1)
    new, truth = rentals(500, 2)
    model = boosting().fit(X, y)
    assert model.n_iter_ < 1000
    assert np.abs(model.predict(new) - truth).mean() < np.abs(y.mean() - truth).mean() / 2


def test_more_rain_means_fewer_bicycles():
    model = boosting().fit(*rentals(2000, 1))
    dry, wet = model.predict([[22, 0, 1, 6], [22, 6, 1, 6]])
    assert dry > 2 * wet


def test_most_days_lie_in_between():
    low, high = between(*rentals(2000, 1))
    X, y = rentals(1000, 2)
    assert 0.7 < np.mean((y >= low.predict(X)) & (y <= high.predict(X))) < 0.9
