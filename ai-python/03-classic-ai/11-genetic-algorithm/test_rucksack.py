"""Tests of the value, the children and the evolution."""

import random
from itertools import product

from rucksack import Thing, child, evolve, exact, value

THINGS = [Thing("a", 3, 4), Thing("b", 4, 5), Thing("c", 2, 3), Thing("d", 5, 6), Thing("e", 1, 1)]


def test_value():
    assert value((True, True, False, False, False), THINGS, 7) == 9
    assert value((True, True, True, False, False), THINGS, 7) == -2


def test_exact_is_the_same_as_trying_everything():
    rng = random.Random(3)
    for _ in range(20):
        things = [Thing(str(i), rng.randint(1, 9), rng.randint(1, 20)) for i in range(8)]
        assert exact(things, 20) == max(value(p, things, 20) for p in product([False, True], repeat=8))


def test_a_child_has_everything_from_its_parents():
    rng = random.Random(0)
    a, b = (True, False, True, False), (True, True, False, False)
    for _ in range(50):
        kid = child(a, b, rng, 0)
        assert all(k in (x, y) for k, x, y in zip(kid, a, b, strict=True))
    assert child(a, a, rng, 0) == a
    assert child(a, a, rng, 1) == tuple(not x for x in a)


def test_the_best_never_gets_worse_and_is_found():
    best = [value(p, THINGS, 9) for p in evolve(THINGS, 9, 25, 20, random.Random(4))]
    assert best == sorted(best)
    assert best[-1] == exact(THINGS, 9)
