"""Tests of the letters. They use the recorded answers."""

from collections import Counter

from letters import LETTERS, TRAYS, WAYS, exam, tray, with_examples, words


def test_all_trays_occur_equally_often():
    assert Counter(t for _, t in LETTERS) == dict.fromkeys(TRAYS, 6)


def test_what_a_program_can_use():
    assert tray(" Praise. ") == "praise" and tray("It is a complaint about a lamp") is None and tray("") is None


def test_the_examples_are_not_in_the_exam():
    shown = {m["content"] for m in with_examples("x")[1:-1]}
    assert not shown & {letter for letter, _ in LETTERS} and with_examples("x")[-1]["content"] == "x"


def test_asking_well_helps():
    assert exam(WAYS["in a hurry"])[1] < exam(WAYS["clear"])[1]


def test_better_ways_are_longer():
    n = [words(w) for w in WAYS.values()]
    assert n == sorted(n)
