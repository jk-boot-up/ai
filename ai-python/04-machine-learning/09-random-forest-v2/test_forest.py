"""Tests of the library form."""

import numpy as np
from forest import forest, importance, spread, tree, wines, with_noise
from sklearn.model_selection import train_test_split


def test_the_data():
    X, y, names = wines()
    assert X.shape == (178, 13) and len(names) == 13 and set(y) == {0, 1, 2}


def test_a_forest_is_better_than_a_tree():
    X, y, _ = wines()
    assert spread(lambda s: forest(40, s), X, y, 2)[0] > spread(tree, X, y, 2)[0] + 0.03


def test_the_free_exam():
    X, y, _ = wines()
    old, new, a, b = train_test_split(X, y, test_size=0.4, random_state=1, stratify=y)
    model = forest(100, oob_score=True).fit(old, a)
    assert abs(model.oob_score_ - model.score(new, b)) < 0.08


def test_random_columns_do_not_matter():
    X, y, names = wines()
    old, new, a, b = train_test_split(with_noise(X), y, test_size=0.4, random_state=1, stratify=y)
    found = dict(importance(forest(100).fit(old, a), new, b, [*names, "random", "yes or no"], 15))
    assert abs(found["random"]) < 0.02 and abs(found["yes or no"]) < 0.02
    assert max(found, key=found.get) in names
    assert np.isfinite(list(found.values())).all()
