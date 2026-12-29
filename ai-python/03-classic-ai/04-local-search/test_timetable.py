"""Tests of the count of clashes, and of three ways to make it small."""

import random
from itertools import product

from timetable import again_and_again, anneal, clashes, climb, random_start

COURSES = ["a", "b", "c", "d", "e", "f"]


def small_school(rng):
    return {str(i): rng.sample(COURSES, 3) for i in range(12)}


def test_clashes():
    pupils = {"Ann": ["a", "b"], "Ben": ["a", "b", "c"]}
    assert clashes({"a": 0, "b": 1, "c": 2}, pupils) == 0
    assert clashes({"a": 0, "b": 0, "c": 1}, pupils) == 2
    assert clashes({"a": 0, "b": 0, "c": 0}, pupils) == 4


def test_climbing_never_gets_worse_and_ends_where_nothing_helps():
    rng = random.Random(0)
    for _ in range(10):
        pupils, start = small_school(rng), random_start(COURSES, 3, rng)
        end, _ = climb(start, pupils, 3)
        assert clashes(end, pupils) <= clashes(start, pupils)
        assert all(clashes({**end, c: h}, pupils) >= clashes(end, pupils) for c in COURSES for h in range(3))


def test_many_starts_and_cooling_find_the_true_best():
    rng = random.Random(5)
    pupils = small_school(rng)
    truth = min(clashes(dict(zip(COURSES, hours, strict=True)), pupils) for hours in product(range(3), repeat=6))
    best, ends = again_and_again(lambda: random_start(COURSES, 3, rng), pupils, 3, 30)
    assert clashes(best, pupils) == min(ends) == truth
    assert clashes(anneal(random_start(COURSES, 3, rng), pupils, 3, 2000, rng), pupils) == truth
