"""Tests of the trees, the drawing and the vote."""

import numpy as np
import pytest
from demo import cars, crowd
from forest import Forest, Tree, right


def test_a_full_tree_knows_everything_by_heart():
    X, y = cars(150, 1)
    assert right(Tree(4, 1, np.random.default_rng(0)).fit(X, y).chance(X) > 0.5, y) == 1


def test_groups_are_not_smaller_than_allowed():
    X, y = cars(100, 1)
    tree = Tree(4, 60, np.random.default_rng(0)).fit(X, y)
    assert len(tree.nodes) == 1 and tree.chance(X[:1])[0] == y.mean()


def test_equal_examples_do_not_hang():
    X = np.ones((10, 4))
    assert Tree(2, 1, np.random.default_rng(0)).fit(X, np.arange(10) < 5).chance(X[:1])[0] == 0.5


def test_the_forest_beats_its_trees():
    X, y = cars(300, 3)
    new, truth = cars(600, 4)
    forest = Forest(40, seed=0).fit(X, y)
    single = np.mean([right(t.chance(new) > 0.5, truth) for t in forest.trees])
    assert right(forest.predict(new), truth) > single + 0.03


def test_the_free_exam_is_honest():
    X, y = cars(400, 5)
    new, truth = cars(800, 6)
    forest = Forest(40, seed=0).fit(X, y)
    known = ~np.isnan(forest.votes_outside)
    assert right(forest.votes_outside[known] > 0.5, y[known]) == pytest.approx(right(forest.predict(new), truth), abs=0.06)


def test_the_same_seed_gives_the_same_forest():
    X, y = cars(80, 1)
    assert np.array_equal(Forest(5, seed=3).fit(X, y).votes(X), Forest(5, seed=3).fit(X, y).votes(X))


def test_the_crowd():
    assert crowd(1, 0.65) == pytest.approx(0.65) and crowd(3, 0.5) == pytest.approx(0.5)
    assert crowd(101, 0.65) > 0.99 and crowd(101, 0.4) < 0.05
