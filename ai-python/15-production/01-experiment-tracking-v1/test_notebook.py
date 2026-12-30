"""Tests of the notebook."""

import pytest
from notebook import Notebook, bakery, by_setting, different, fingerprint, train

X, Y = bakery()
S = {"bends": 3, "calm": 0.1, "seed": 0}


@pytest.fixture
def book(tmp_path):
    return Notebook(tmp_path / "runs.jsonl")


def test_the_same_settings_give_the_same_result():
    assert train(X, Y, S) == train(X, Y, S) != train(X, Y, {**S, "seed": 1})


def test_a_single_number_changes_the_fingerprint():
    z = Y.copy()
    z[0] += 1e-9
    assert fingerprint(X, Y) == fingerprint(X.copy(), Y.copy()) != fingerprint(X, z)


def test_everything_is_written_down_and_nothing_is_lost(book):
    assert book.read() == []
    a, b = book.run(X, Y, **S), book.run(X, Y, **{**S, "bends": 1})
    assert Notebook(book.file).read() == [a, b] and [a["run"], b["run"]] == [1, 2] and book.best()[0] == a


def test_again(book):
    e = book.run(X, Y, **S)
    assert book.again(1, X, Y) == (True, e["off"]) and book.again(1, X, Y + 1)[0] is False


def test_differences_and_averages(book):
    a, b = book.run(X, Y, **S), book.run(X, Y, **{**S, "seed": 4})
    assert different(a, b) == {"seed": (0, 4)} and by_setting([a, b], "bends")[3][1] == min(a["off"], b["off"])
