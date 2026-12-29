"""Tests of the disorder, the gain and the tree."""

import pytest
from demo import QUESTIONS, data, many
from tree import Node, decide, disorder, gain, grow, leaves


def test_disorder():
    assert disorder(["a", "a"]) == 0
    assert disorder(["a", "b"]) == 1
    assert disorder(["a", "b", "c", "d"]) == 2


def test_gain_of_a_perfect_and_a_useless_question():
    days = [{"q": "x", "r": "s"}, {"q": "y", "r": "s"}]
    assert gain(days, ["yes", "no"], "q") == 1 and gain(days, ["yes", "no"], "r") == 0


def test_the_known_tree():
    days, answers = data()
    tree = grow(days, answers, QUESTIONS)
    assert tree.question == "sky"
    assert tree.branches["cloudy"].answer == "yes" and tree.branches["sunny"].question == "air" and tree.branches["rainy"].question == "wind"
    assert [decide(tree, d) for d in days] == answers
    assert gain(days, answers, "sky") == pytest.approx(0.2467, abs=1e-3)


def test_a_reply_that_was_never_seen():
    days, answers = data()
    assert decide(grow(days, answers, QUESTIONS), {"sky": "green"}) == "yes"


def test_limits_keep_the_tree_small():
    days, answers = data()
    assert grow(days, answers, QUESTIONS, deepest=0) == Node("yes")
    assert leaves(grow(days, answers, QUESTIONS, smallest=5)) < leaves(grow(days, answers, QUESTIONS))


def test_a_deep_tree_learns_by_heart():
    known, new = many(200, 1), many(2000, 2)

    def right(tree, part):
        return sum(decide(tree, d) == a for d, a in zip(*part, strict=True)) / len(part[0])
    small, deep = (grow(*known, list(known[0][0]), d) for d in (2, 7))
    assert right(deep, known) > right(small, known) and right(deep, new) < right(small, new)
