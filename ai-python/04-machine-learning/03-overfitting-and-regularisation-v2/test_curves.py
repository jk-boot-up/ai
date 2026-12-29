"""Tests of the library form."""

import numpy as np
from curves import curve, line, mistake, shopping, train
from demo import day


def test_a_price_helps_on_new_points():
    known, new = day(30, 1), day(300, 2)
    wild, ridge = train(curve("none"), *known), train(curve("ridge"), *known)
    assert mistake(wild, *known) <= mistake(ridge, *known)
    assert mistake(ridge, *new) < mistake(wild, *new)


def test_the_lasso_finds_what_matters():
    X, y, names = shopping(200, 1)
    weights = train(line("lasso"), X, y)[-1].coef_
    strongest = {names[i] for i in np.argsort(-np.abs(weights))[:3]}
    assert strongest == {"income", "children", "distance"}
    assert np.sum(np.abs(weights) < 1e-6) >= 5


def test_ridge_keeps_everything():
    X, y, _ = shopping(100, 1)
    assert np.all(np.abs(train(line("ridge"), X, y)[-1].coef_) > 0)


def test_with_few_customers_both_beat_no_price():
    old, new = shopping(50, 3), shopping(1000, 4)
    plain = mistake(train(line("none"), *old[:2]), *new[:2])
    assert max(mistake(train(line(k), *old[:2]), *new[:2]) for k in ("ridge", "lasso")) < plain
