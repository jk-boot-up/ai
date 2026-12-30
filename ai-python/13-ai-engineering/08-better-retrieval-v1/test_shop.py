"""Tests of the shop."""

import numpy as np
import pytest
from shop import ByMeaning, ByWords, first_right, questions, ranking, second_look, shelf, together

A = shelf()
T = [a["text"] for a in A]
Q = questions(A, 25, 3)


@pytest.fixture(scope="module")
def ways():
    w, m = ByWords(T), ByMeaning(T)
    return (lambda q: ranking(w.scores(q))), (lambda q: ranking(m.scores(q)))


def test_every_number_exists_once_and_every_question_has_an_answer():
    assert len({a["code"] for a in A}) == len(A) == 72 and all(fits for qs in Q.values() for _, fits in qs)


def test_each_is_good_at_something_else(ways):
    w, m = ways
    assert first_right(w, Q["by number"]) == 1 > first_right(m, Q["by number"]) and first_right(m, Q["by meaning"]) > 0.9 > first_right(w, Q["by meaning"])


def test_together():
    assert together([1, 2, 3], [3, 1]) == [1, 3, 2] and together([], [5]) == [5] and ranking(np.array([0, 2, 1])) == [1, 2]


def test_both_keep_the_strengths(ways):
    w, m = ways
    assert min(first_right(lambda q: together(w(q), m(q)), Q[k]) for k in ("by number", "by meaning")) > 0.9


def test_the_second_look_minds_the_small_word():
    hood = [i for i, a in enumerate(A) if "hood" in a["has"]][:1]
    zips = [i for i, a in enumerate(A) if a["has"] == {"zip", "buttons"}][:1]
    assert second_look("with zip without hood", hood + zips, A) == zips + hood and second_look("anything", [4, 2], A) == [4, 2]
