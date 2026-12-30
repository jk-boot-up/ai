"""Tests of the bench."""

import numpy as np
import pytest
from bench import COLUMNS, afterwards, both, clerks, gap, measure, people, plain, right, while_learning


@pytest.fixture(scope="module")
def data():
    return people(6000), people(6000, 5)


def test_everybody_pays_back_equally_often(data):
    assert data[0].groupby(["part", "age"])["pays"].mean().max() - data[0].groupby(["part", "age"])["pays"].mean().min() < 0.06


def test_measure_by_hand(data):
    p, _ = data
    yes = clerks(p)
    m = (p["part"] == "hill") & p["pays"]
    assert measure(p, yes, ["part"]).loc["hill", "good"] == pytest.approx(yes[m].mean())


def test_the_worst_group_is_hidden_in_a_combination(data):
    p, q = data
    yes = plain(p, clerks(p)).predict(q[COLUMNS])
    assert gap(q, yes, ["part", "age"]) > max(gap(q, yes, ["part"]), gap(q, yes, ["age"]))


def test_stepping_in_helps(data):
    p, q = data
    m = plain(p, p["pays"])
    before = m.predict(q[COLUMNS])
    a = while_learning(p, p["pays"], 0.01).predict(q[COLUMNS], random_state=0)
    b = afterwards(m, p, p["pays"]).predict(q[COLUMNS], sensitive_features=both(q), random_state=0)
    for y in (a, b):
        assert gap(q, np.asarray(y), ["part", "age"]) < gap(q, before, ["part", "age"]) and right(q, y) > right(q, before) - 0.07  # it costs something, but not much
