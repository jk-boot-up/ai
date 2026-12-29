"""Tests of the rule of Bayes against counting and against trying it out."""

import pytest
from chances import Checkup, after_another_positive, count_people, ill_if_positive, try_it_out

TEST = Checkup(0.01, 0.9, 0.09)


def test_everybody_is_in_one_group():
    groups = count_people(TEST, 1000)
    assert sum(groups.values()) == pytest.approx(1000)
    assert groups["ill and found"] == pytest.approx(9)
    assert groups["healthy but alarmed"] == pytest.approx(89.1)


def test_the_rule_is_the_same_as_counting():
    groups = count_people(TEST, 1000)
    counted = groups["ill and found"] / (groups["ill and found"] + groups["healthy but alarmed"])
    assert ill_if_positive(TEST) == pytest.approx(counted)


def test_trying_it_out_comes_close():
    assert try_it_out(TEST, 300_000, 1) == pytest.approx(ill_if_positive(TEST), abs=0.01)


def test_a_perfect_test_and_a_useless_one():
    assert ill_if_positive(Checkup(0.01, 1, 0)) == 1
    assert ill_if_positive(Checkup(0.2, 0.5, 0.5)) == pytest.approx(0.2)       # a coin toss teaches nothing


def test_nobody_is_ever_positive():
    assert ill_if_positive(Checkup(0.1, 0, 0)) == 0
    assert try_it_out(Checkup(0.1, 0, 0), 100, 0) == 0


def test_another_positive_test_makes_it_likelier():
    assert TEST.ill < ill_if_positive(TEST) < after_another_positive(TEST) < 1
