"""Tests of the notebook."""

import numpy as np
import pytest
from notebook import Notebook, bakery, good_enough, model, predict


@pytest.fixture(scope="module")
def filled(tmp_path_factory):
    n, (x, y) = Notebook(tmp_path_factory.mktemp("n")), bakery()
    ids = [n.attempt(x, y, b, 0.1, w) for b, w in ((1, "Ann"), (3, "Ann"), (9, "Bob"))]
    return n, ids


def test_everything_is_written_down(filled):
    t = filled[0].table()
    assert len(t) == 3 and set(t["bends"]) == {"1", "3", "9"} and t["off"].is_monotonic_increasing and (t["data"].str.len() == 8).all()


def test_questions(filled):
    assert len(filled[0].table("tags.who = 'Bob'")) == 1 and len(filled[0].table("metrics.off > 999")) == 0


def test_the_model_comes_back(filled):
    x, y = bakery()
    saved = filled[0].fetch(filled[1][1])
    assert predict(saved, 0.5) == pytest.approx(model(3, 0.1).fit(x, y).predict(np.array([[0.5]]))[0])


def test_simple_is_preferred(filled):
    t = filled[0].table()
    assert int(good_enough(t)["bends"]) <= int(t.iloc[0]["bends"])
