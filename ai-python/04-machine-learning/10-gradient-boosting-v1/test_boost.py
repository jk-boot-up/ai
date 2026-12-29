"""Tests of the smallest tree and of the team."""

import numpy as np
import pytest
from boost import Boosting, best_stump, mistake
from demo import rentals


def test_the_best_stump_by_trying_everything():
    rng = np.random.default_rng(0)
    for _ in range(20):
        X, wrong = rng.integers(0, 6, (15, 2)).astype(float), rng.normal(size=15)
        found = ((wrong - best_stump(X, wrong)(X)) ** 2).sum()
        best = min(((wrong[m] - wrong[m].mean()) ** 2).sum() + ((wrong[~m] - wrong[~m].mean()) ** 2).sum()
                   for c in range(2) for p in np.unique(X[:, c])[:-1] for m in [X[:, c] <= p])
        assert found == pytest.approx(best)


def test_equal_rows_give_the_average():
    assert best_stump(np.ones((4, 1)), np.array([1.0, 2, 3, 6]))(np.ones((1, 1)))[0] == 3


def test_known_days_get_better_with_every_helper():
    X, y = rentals(200, 1)
    model = Boosting(60, 0.2).fit(X, y)
    squares = [((model.predict(X, k) - y) ** 2).mean() for k in range(61)]
    assert all(b <= a + 1e-9 for a, b in zip(squares, squares[1:], strict=False))


def test_no_helper_means_the_average():
    X, y = rentals(50, 1)
    assert Boosting(3).fit(X, y).predict(X, 0) == pytest.approx(np.full(50, y.mean()))


def test_the_team_beats_the_average_on_new_days():
    model = Boosting(200, 0.1).fit(*rentals(400, 1))
    X, y = rentals(500, 2)
    assert mistake(model.predict(X), y) < mistake(np.full(500, model.start), y) / 2.5
