"""Tests of the network against sums by hand and against made-up nights."""

import random
from itertools import product

import pytest
from garden import GARDEN


def test_all_worlds_together_are_certain():
    names = [n.name for n in GARDEN.nodes]
    assert sum(GARDEN.world(dict(zip(names, v, strict=True))) for v in product([True, False], repeat=4)) == pytest.approx(1)


def test_by_hand():
    wet_and_rain = 0.2 * (0.01 * 0.99 + 0.99 * 0.9)
    wet_and_dry_night = 0.8 * 0.4 * 0.9
    assert GARDEN.ask("rain", {"wet grass": True}) == pytest.approx(wet_and_rain / (wet_and_rain + wet_and_dry_night))
    assert GARDEN.ask("rain") == pytest.approx(0.2)


def test_what_was_seen_is_certain():
    assert GARDEN.ask("rain", {"rain": True}) == 1 and GARDEN.ask("rain", {"rain": False}) == 0


def test_explaining_away():
    assert GARDEN.ask("rain", {"wet grass": True, "sprinkler": True}) < GARDEN.ask("rain", {"wet grass": True})


@pytest.mark.parametrize("seen", [{"wet grass": True}, {"wet street": False, "wet grass": True}, {}])
def test_playing_comes_close(seen):
    answer, kept = GARDEN.play("rain", seen, 60_000, random.Random(1))
    assert kept > 1000 and answer == pytest.approx(GARDEN.ask("rain", seen), abs=0.02)


def test_something_impossible():
    with pytest.raises(ValueError):
        GARDEN.ask("wet street", {"rain": False, "sprinkler": False, "wet grass": True})
