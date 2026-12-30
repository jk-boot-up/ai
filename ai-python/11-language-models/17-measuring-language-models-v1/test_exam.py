"""Tests of the examiner."""

import numpy as np
import pytest
from exam import answers, arena, fair, ladder, overlap, really_better, span, tidy, without_luck


def test_tidying_up():
    assert tidy("The answer is: PARIS!") == "paris" and fair("it is 7.", ["seven", "7"]) and not fair("17", ["7"])


def test_overlap():
    assert overlap("red ball", "red ball") == 1 and overlap("cat", "dog") == 0 and overlap("red ball", "ball") == pytest.approx(2 / 3)


def test_luck():
    assert without_luck(0.25, 4) == 0 and without_luck(1, 4) == 1


def test_the_span_contains_the_truth():
    r = np.random.default_rng(0)
    hits = [(lambda s: s[0] <= 0.7 <= s[1])(span(int(k), 100)) for k in r.binomial(100, 0.7, 2000)]
    assert 0.92 < np.mean(hits) < 0.98


def test_really_better():
    a = np.zeros(100, bool)
    assert really_better(a, ~a) == 1 and really_better(a, a) == 0


def test_the_ladder_finds_the_strength():
    real = {"x": 1200.0, "y": 1000.0, "z": 800.0}
    assert ladder(arena(real, 6000)) == pytest.approx(real, abs=40)


def test_whoever_knows_the_exam_is_right():
    d = np.full(50, 9.0)
    assert answers(0, d, 0, np.ones(50, bool)).all() and answers(0, d, 0).mean() < 0.1
