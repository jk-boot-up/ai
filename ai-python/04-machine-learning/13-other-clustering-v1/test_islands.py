"""Tests, also against the library."""

import numpy as np
import pytest
from demo import kilometres, lights
from islands import ALONE, cut, dbscan, family_tree
from scipy.cluster.hierarchy import linkage
from sklearn.cluster import DBSCAN


def test_by_hand_on_a_line():
    X = np.array([[0.0], [1], [2], [10], [11], [12], [30]])
    assert dbscan(X, 1.0, 3).tolist() == [0, 0, 0, 1, 1, 1, ALONE]


@pytest.mark.parametrize("seed", range(5))
def test_the_same_as_the_library(seed):
    X = np.random.default_rng(seed).random((120, 2))
    ours, theirs = dbscan(X, 0.09, 4), DBSCAN(eps=0.09, min_samples=4).fit(X)
    assert np.array_equal(ours == ALONE, theirs.labels_ == ALONE)
    core = theirs.core_sample_indices_
    pairs = set(zip(ours[core].tolist(), theirs.labels_[core].tolist(), strict=True))
    assert len(pairs) == ours.max() + 1 == theirs.labels_.max() + 1


def test_the_two_villages():
    group = dbscan(lights(), 0.7, 4)
    assert len(set(group[:90])) == 1 and group[0] not in group[90:]


@pytest.mark.parametrize("seed", range(3))
def test_the_tree_is_the_same_as_in_scipy(seed):
    X = np.random.default_rng(seed).random((25, 2))
    theirs = linkage(X, "single")
    assert [(a, b) for a, b, _ in family_tree(X)] == [(int(min(r[:2])), int(max(r[:2]))) for r in theirs]
    assert [w for *_, w in family_tree(X)] == pytest.approx(theirs[:, 2].tolist())


def test_cutting_at_the_bottom_and_at_the_top():
    X = kilometres()
    tree = family_tree(X)
    assert len(set(cut(tree, 7, 0))) == 7 and set(cut(tree, 7, 1000)) == {0}
