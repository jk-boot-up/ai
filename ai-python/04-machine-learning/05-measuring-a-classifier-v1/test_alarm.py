"""Tests of the four counts and the measures, with small cases by hand."""

import random

import pytest
from alarm import Counts, area, cheapest, count, roc


def test_counts_by_hand():
    c = count([1, 5, 6, 9], [False, True, False, True], 5)
    assert c == Counts(found=2, false_alarm=1, missed=0, calm=1)
    assert c.right == 0.75 and c.precision == pytest.approx(2 / 3) and c.recall == 1 and c.f1 == pytest.approx(0.8)


def test_no_alarm_at_all():
    c = count([1, 2], [True, False], 9)
    assert (c.precision, c.recall, c.f1) == (0, 0, 0)


def test_a_lower_limit_never_misses_more():
    rng = random.Random(0)
    smoke, fire = [rng.random() for _ in range(300)], [rng.random() < 0.3 for _ in range(300)]
    missed = [count(smoke, fire, limit / 10).missed for limit in range(11)]
    assert missed == sorted(missed)


def test_the_area_is_the_chance_of_the_right_order():
    rng = random.Random(1)
    fire = [rng.random() < 0.4 for _ in range(120)]
    smoke = [float(rng.randint(0, 6) + 2 * f) for f in fire]
    pairs = [(a > b) + (a == b) / 2 for a, f in zip(smoke, fire, strict=True) if f for b, g in zip(smoke, fire, strict=True) if not g]
    assert area(roc(smoke, fire)) == pytest.approx(sum(pairs) / len(pairs))


def test_perfect_and_upside_down():
    assert area(roc([1, 2, 3, 4], [False, False, True, True])) == 1
    assert area(roc([4, 3, 2, 1], [False, False, True, True])) == 0


def test_expensive_misses_make_the_alarm_sensitive():
    rng = random.Random(2)
    fire = [rng.random() < 0.2 for _ in range(400)]
    smoke = [rng.gauss(5 if f else 3, 1) for f in fire]
    assert cheapest(smoke, fire, 100, 1) < cheapest(smoke, fire, 1, 1)
