"""Tests of the counting phone."""

import random

import pytest
from phone import MESSAGES, Phone


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_all_chances_add_up_to_one(n):
    p = Phone(n)
    everything = sum(p.chance(w, p.before("see you")) for w in p.words)
    unknown = p.chance("elephant", p.before("see you"))
    assert everything + unknown == pytest.approx(1) and unknown > 0


def test_counting():
    p = Phone(2, ["a b", "a c", "a b"])
    assert p.after[("a",)] == {"b": 2, "c": 1} and p.suggest("a")[0][0] == "b"


def test_only_the_last_words_matter():
    p = Phone(3)
    assert p.suggest("the bus is late so i am") == p.suggest("hello i am")


def test_a_longer_memory_knows_old_messages_better():
    marks = [Phone(n).surprise(MESSAGES) for n in (1, 2, 3)]
    assert marks == sorted(marks, reverse=True)


def test_little_courage_is_repeatable():
    p = Phone(3)
    assert p.write("see", random.Random(0), 0.01) == p.write("see", random.Random(1), 0.01)
