"""Tests of the counts, the chances and the filter."""

import math

import pytest
from demo import GOOD, SPAM, many
from spam import SpamFilter, words


@pytest.fixture
def trained():
    f = SpamFilter()
    for mail in SPAM:
        f.learn(mail, True)
    for mail in GOOD:
        f.learn(mail, False)
    return f


def test_words():
    assert words("Win MONEY, now! Don't wait.") == ["win", "money", "now", "don't", "wait"]


def test_the_chances_of_all_words_add_up_to_one(trained):
    everything = set(trained.counts[True]) | set(trained.counts[False])
    for spam in (True, False):
        assert sum(trained.chance_of_word(w, spam) for w in everything) == pytest.approx(1)


def test_the_rule_of_bayes_by_hand():
    f = SpamFilter()
    f.learn("a a b", True)
    f.learn("b", False)
    spam = 0.5 * (3 / 5)
    good = 0.5 * (1 / 3)
    assert f.chance("a") == pytest.approx(spam / (spam + good))


def test_the_mails_it_knows(trained):
    assert all(trained.chance(m) > 0.5 for m in SPAM)
    assert all(trained.chance(m) < 0.5 for m in GOOD)


def test_unknown_words_change_nothing(trained):
    assert trained.chance("zebra") == pytest.approx(0.5)
    assert trained.chance("free zebra") == pytest.approx(trained.chance("free"))


def test_a_very_long_mail_does_not_break_it(trained):
    assert math.isfinite(trained.chance("free " * 100_000))


def test_more_mails_help():
    def right(n):
        f = SpamFilter()
        for mail, spam in many(n, 1):
            f.learn(mail, spam)
        test = many(1000, 2)
        return sum((f.chance(m) > 0.5) == s for m, s in test) / len(test)
    assert right(2000) > right(10) and right(2000) > 0.75
