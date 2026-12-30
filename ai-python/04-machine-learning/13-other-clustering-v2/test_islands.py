"""Tests of the comparison."""

import numpy as np
import pytest
from islands import SHAPES, agreement, ways


def test_agreement_ignores_the_names():
    assert agreement(np.array([5, 5, 2, 2]), np.array([0, 0, 1, 1])) == 1
    rng = np.random.default_rng(0)
    assert abs(agreement(rng.integers(0, 3, 2000), rng.integers(0, 3, 2000))) < 0.02


@pytest.mark.parametrize("seed", range(3))
def test_crowds_find_rings_and_kmeans_does_not(seed):
    X, truth = SHAPES["a ring in a ring"](450, np.random.default_rng(seed))
    assert agreement(ways(2)["DBSCAN"](X), truth) > 0.95 and agreement(ways(2)["k-means"](X), truth) < 0.1


@pytest.mark.parametrize("seed", range(3))
def test_kmeans_wins_on_round_clouds(seed):
    X, truth = SHAPES["round clouds"](450, np.random.default_rng(seed))
    assert agreement(ways(3)["k-means"](X), truth) > agreement(ways(3)["DBSCAN"](X), truth) + 0.1
