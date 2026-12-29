"""Tests of the store, the questions and the facts that follow."""

import random

from demo import family
from family import Knowledge, grow


def test_adding_twice():
    known = Knowledge()
    assert known.add("a", "likes", "b") and not known.add("a", "likes", "b")
    assert len(known.facts) == 1


def test_find_is_the_same_as_looking_at_every_fact():
    rng, known = random.Random(0), Knowledge()
    for _ in range(200):
        known.add(rng.choice("abcde"), rng.choice(["r", "s"]), rng.choice("abcde"))
    for s in (None, *"abcde", "z"):
        for r in (None, "r", "s"):
            for t in (None, *"abcde"):
                assert known.find(s, r, t) == sorted(f for f in known.facts if s in (None, f[0]) and r in (None, f[1]) and t in (None, f[2]))


def test_questions_share_their_blanks():
    assert {(a["?p"], a["?c"]) for a in family().ask("?p parent-of ?c", "?c lives-in Rome")} == {("Paul", "Lena"), ("Eva", "Nina"), ("Jan", "Nina")}
    assert family().ask("?p parent-of ?c", "?c lives-in Paris") == []


def test_the_same_blank_twice_in_one_sentence():
    known = Knowledge()
    known.add("a", "likes", "a")
    known.add("a", "likes", "b")
    assert known.ask("?x likes ?x") == [{"?x": "a"}]


def test_new_facts():
    known = family()
    assert grow(known) > 0
    assert ("Lena", "cousin-of", "Nina") in known.facts and ("Max", "sibling-of", "Lena") in known.facts
    assert ("Karl", "grandparent-of", "Nina") in known.facts and ("Lena", "cousin-of", "Max") not in known.facts
    assert grow(known) == 0


def test_connection():
    chain = family().connection("Max", "baker")
    assert chain[-1] == ("Nina", "works-as", "baker")
    assert all({a[0], a[2]} & {b[0], b[2]} for a, b in zip(chain, chain[1:], strict=False))
    assert family().connection("Max", "Atlantis") == []
