"""Tests of the referee."""

import random

import pytest
from referee import PLACES, Flat, Report, every_time, judge, margin, orderly


def test_the_same_seed_gives_the_same_flat():
    assert Flat(3).key == Flat(3).key and len({Flat(i).key for i in range(200)}) == len(PLACES)


def test_the_orderly_one_always_finds_it():
    f = Flat(1)
    assert "have found" in orderly(f, random.Random(0)) and f.found and judge("orderly", 200).solved == 1


def test_the_guesser_exaggerates():
    r = judge("guesser", 300)
    assert r.says == 1 > r.solved > 0.4


def test_failures_are_paid_for_as_well():
    assert Report(1, 0.5, 10, 10).cents_per_success == 20 and Report(1, 0, 10, 10).cents_per_success == float("inf")


def test_margin_gets_smaller():
    assert margin(0.9, 10) > margin(0.9, 100) > margin(0.9, 1000) and margin(0.5, 100) == pytest.approx(0.098)


def test_every_time():
    assert every_time(0.9, 5) == pytest.approx(0.59049) and every_time(1, 100) == 1
