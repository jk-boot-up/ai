"""Tests of the bells and of going back and forth."""

import numpy as np
import pytest
from demo import feet
from mixture import Mixture, begin, history, improve
from scipy.stats import norm
from sklearn.mixture import GaussianMixture


def test_the_height_is_that_of_a_bell_curve():
    m = Mixture(np.array([0.3, 0.7]), np.array([0.0, 4.0]), np.array([1.0, 2.0]))
    assert m.heights([1.0])[0] == pytest.approx([0.3 * norm.pdf(1), 0.7 * norm.pdf(1, 4, 2)])


def test_belonging_adds_up_to_one():
    x, _ = feet()
    assert begin(x, 3).belongs(x).sum(axis=1) == pytest.approx(np.ones(len(x)))


def test_sure_belonging_gives_plain_averages():
    m = improve(np.array([1.0, 3, 10, 14]), np.array([[1.0, 0], [1, 0], [0, 1], [0, 1]]))
    assert m.middle.tolist() == [2, 12] and m.width.tolist() == [1, 2] and m.share.tolist() == [0.5, 0.5]


@pytest.mark.parametrize("seed", range(4))
def test_every_round_explains_the_values_better(seed):
    x, _ = feet(seed)
    marks = [m.fit_of(x) for m in history(x, begin(x, 2))]
    assert all(b >= a - 1e-9 for a, b in zip(marks, marks[1:], strict=False))


def test_the_same_as_the_library():
    x, _ = feet()
    ours = history(x, begin(x, 2), 1000, 1e-10)[-1]
    theirs = GaussianMixture(2, tol=1e-9, max_iter=2000, reg_covar=0, random_state=0).fit(x[:, None])
    assert np.sort(theirs.means_.ravel()) == pytest.approx(ours.middle, abs=0.05)
