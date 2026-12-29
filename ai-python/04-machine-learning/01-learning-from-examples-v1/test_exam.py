"""Tests of the piles, the two learners and the marks."""

import random

import pytest
from exam import Example, Memory, Rule, mark, pick_apples, split


@pytest.fixture
def apples():
    return pick_apples(500, random.Random(0))


def test_the_piles_share_nothing_and_lose_nothing(apples):
    train, check, test = split(apples, random.Random(1))
    assert (len(train), len(check), len(test)) == (300, 100, 100)
    assert sorted(map(repr, train + check + test)) == sorted(map(repr, apples))


def test_memory_is_perfect_on_what_it_knows(apples):
    train, check, _ = split(apples, random.Random(1))
    memory = Memory().learn(train)
    assert mark(memory, train) > 0.98
    assert mark(memory, check) < 0.7


def test_the_rule_is_close_to_the_truth(apples):
    train, check, _ = split(apples, random.Random(1))
    rule = Rule().learn(train)
    assert rule.margin == pytest.approx(1, abs=0.6)
    assert mark(rule, check) > 0.8


def test_without_surprises_the_rule_is_nearly_perfect():
    rng = random.Random(5)
    assert mark(Rule().learn(pick_apples(1000, rng, 0)), pick_apples(1000, rng, 0)) > 0.97


def test_mark():
    assert mark(Rule(0), [Example(5, 1, True), Example(1, 5, True)]) == 0.5
