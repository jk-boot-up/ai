"""Tests of the library form."""

import random

from articles import PARTS, newspaper, pairs, sorter, strongest_words, topics, typos


def test_the_newspaper_is_repeatable():
    assert newspaper(30, 1) == newspaper(30, 1) and set(newspaper(30, 1)[1]) == set(PARTS)


def test_typos_keep_the_letters():
    t = "the striker scored a goal"
    m = typos(t, random.Random(0), 1.0)
    assert m != t and sorted(m) == sorted(t)


def test_pieces_survive_typos():
    texts, kinds = newspaper(300, 0)
    new, y = newspaper(150, 1)
    r = random.Random(0)
    messy = [typos(t, r) for t in new]
    words, pieces = sorter().fit(texts, kinds), sorter(True).fit(texts, kinds)
    assert words.score(new, y) > 0.9 and pieces.score(messy, y) > words.score(messy, y)


def test_strong_words_belong_to_the_page():
    model = sorter().fit(*newspaper(300, 0))
    said = " ".join(" ".join(p) for p in PARTS["sport"])
    assert all(w in said for w in strongest_words(model)["sport"])


def test_pairs_and_topics():
    assert "bank lost" in pairs("the bank lost") and topics(newspaper(60, 0)[0], 2).shape == (60, 2)
