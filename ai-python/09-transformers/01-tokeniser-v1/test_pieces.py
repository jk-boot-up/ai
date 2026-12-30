"""Tests of the scissors and the glue."""

import pytest
from pieces import TEXT, Tokeniser, glue, split_words


def test_words():
    assert split_words("the old man, he sat.") == ["the", "_old", "_man", ",", "_he", "_sat", "."]


def test_glue():
    assert glue(("a", "b", "a", "b", "c"), ("a", "b")) == ("ab", "ab", "c") and glue(("a", "a", "a"), ("a", "a")) == ("aa", "a")


def test_the_most_frequent_pair_comes_first():
    t = Tokeniser("low low low lot", 2)
    assert t.rules[0] == ("l", "o") and t.often[0] == 4


@pytest.mark.parametrize("steps", [0, 15, 60])
def test_nothing_gets_lost(steps):
    t = Tokeniser(TEXT, steps)
    assert t.decode(t.encode(TEXT)) == TEXT.replace("\n", " ")


def test_more_rules_make_it_shorter():
    sizes = [len(Tokeniser(TEXT, s).encode(TEXT)) for s in (0, 20, 60)]
    assert sizes == sorted(sizes, reverse=True)
