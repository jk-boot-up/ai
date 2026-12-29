"""Tests of the model with several columns."""

import numpy as np
import pytest
from flats import COLUMNS, by_numpy, fit, flats, usual_mistake


def test_finds_the_true_numbers():
    model = fit(flats(5000, 0), COLUMNS)
    assert model.coef_ == pytest.approx([3, 4, -2], abs=0.3)
    assert model.intercept_ == pytest.approx(80, abs=4)


def test_the_same_as_numpy():
    table = flats(100, 1)
    model = fit(table, COLUMNS)
    assert np.allclose(by_numpy(table[COLUMNS].to_numpy(), table["price"].to_numpy()), [*model.coef_, model.intercept_])


def test_more_columns_help_on_new_flats():
    old, new = flats(200, 1), flats(500, 2)
    mistakes = [usual_mistake(fit(old, COLUMNS[:k]), new, COLUMNS[:k]) for k in (1, 2, 3)]
    assert mistakes[2] < mistakes[1] and mistakes[2] < mistakes[0]


def test_the_mistake_is_never_smaller_than_the_noise():
    old, new = flats(1000, 1), flats(2000, 2)
    assert usual_mistake(fit(old, COLUMNS), new, COLUMNS) == pytest.approx(20 * np.sqrt(2 / np.pi), rel=0.08)
