"""Tests of choosing."""

import itertools
import random

import pytest
from choose import NEXT, SOUP, chances, draw, not_again, only_best, only_likely, safest, several_drafts


@pytest.mark.parametrize("warmth", [0.1, 1.0, 5.0])
def test_chances_add_up(warmth):
    c = chances(SOUP, warmth)
    assert sum(c.values()) == pytest.approx(1) and max(c, key=c.get) == safest(SOUP) == "salt"


def test_warmth():
    assert chances(SOUP, 0.1)["salt"] > 0.99 and max(chances(SOUP, 1000).values()) == pytest.approx(1 / 9, abs=0.001)


def test_cutting_off():
    assert list(only_best(SOUP, 2)) == ["salt", "pepper"] and list(only_likely(SOUP, 0.01)) == ["salt"] and only_likely(SOUP, 1.1) == SOUP
    assert {draw(only_best(SOUP, 2), random.Random(i)) for i in range(50)} == {"salt", "pepper"}


def test_not_again():
    assert not_again({"a": 1.0, "b": 0.0}, ["a", "a"], 2)["a"] == -3


def test_many_drafts_find_the_best_sentence():
    best = 0.0
    for n in range(1, 5):
        for ws in itertools.product(NEXT, repeat=n):
            chance = 1.0
            for a, b in itertools.pairwise(("<start>", *ws, "<end>")):
                chance *= NEXT.get(a, {}).get(b, 0)
            best = max(best, chance)
    assert several_drafts(10)[1] == pytest.approx(best)
