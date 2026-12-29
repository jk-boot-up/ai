"""Tests of the library form."""

import numpy as np
import pytest
from alarm import limit_for, model, nights, summary, table


def test_the_table_counts_every_night():
    X, y = nights(3000, 1)
    said = model().fit(X, y).predict(X)
    t = table(y, said)
    assert t.sum() == 3000 and np.trace(t) == np.sum(said == y)
    assert t.sum(axis=1).tolist() == np.bincount(y, minlength=3).tolist()


def test_the_limit_keeps_its_promise():
    rng = np.random.default_rng(0)
    truth = rng.random(2000) < 0.1
    chances = np.clip(rng.normal(0.3 + 0.3 * truth, 0.15), 0, 1)
    limit = limit_for(chances, truth, 0.9)
    assert np.mean(chances[truth] >= limit) >= 0.9
    assert np.mean(chances[truth] >= limit + 0.02) < 0.93


def test_summary_of_perfect_and_guessing():
    truth = np.arange(1000) < 100
    assert summary(truth.astype(float), truth) == (1, 1)
    roc, pr = summary(np.random.default_rng(0).random(1000), truth)
    assert roc == pytest.approx(0.5, abs=0.07) and pr < 0.2


def test_balanced_finds_more_fires():
    X, y = nights(8000, 1)
    X_new, y_new = nights(8000, 2)
    plain, balanced = (model(b).fit(X, y).predict(X_new) for b in (False, True))
    assert np.sum(balanced[y_new == 2] == 2) > np.sum(plain[y_new == 2] == 2)
