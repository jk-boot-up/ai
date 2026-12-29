"""Tests: both directions agree with looking at every possible world."""

import random

from demo import FACTS, RULES
from detective import Rule, backward, follows, forward, rule


def test_reading_a_rule():
    assert rule("a and b -> c") == Rule(frozenset({"a", "b"}), "c")


def test_the_case():
    known, _ = forward(FACTS, RULES)
    assert "Tom ate the cake" in known and "Mia touched the cake" not in known
    assert backward("Tom ate the cake", FACTS, RULES)[-1].startswith("Tom ate the cake: because")


def test_circles_do_not_hang():
    circle = [rule("a -> b"), rule("b -> a")]
    assert backward("a", set(), circle) is None
    assert forward({"a"}, circle)[0] == {"a", "b"}


def test_against_every_possible_world():
    rng, names = random.Random(7), list("abcdef")
    for _ in range(80):
        facts = set(rng.sample(names, 2))
        rules = [Rule(frozenset(rng.sample(names, rng.randint(1, 2))), rng.choice(names)) for _ in range(5)]
        known, _ = forward(facts, rules)
        for goal in names:
            truth = follows(facts, rules, goal, names)
            assert (goal in known) == truth == (backward(goal, facts, rules) is not None)


def test_a_wet_street_does_not_prove_rain():
    assert not follows({"wet"}, [rule("rain -> wet")], "rain", ["rain", "wet"])
