"""Tests of the adventure."""

import pytest
from dungeon import STONES, Guardian, Master, duel, evening, honest, person
from wish import Painter


@pytest.fixture(scope="module")
def guardians():
    return [Guardian(g) for g in (0, 60, 3000)]


def test_he_teaches_himself_the_winning_move(guardians):
    assert guardians[2].perfect() == 1 and guardians[0].perfect() < 0.6 and guardians[2].move(7) == 3


def test_a_perfect_player_who_starts_always_wins(guardians):
    won, history = duel(guardians[2], person(1), True)
    assert won and history[-1] == 0 and history[0] == STONES - 1 and not duel(guardians[2], person(0, 3), False)[0]


def test_nobody_can_cheat(guardians):
    with pytest.raises(ValueError):
        duel(guardians[0], lambda n: 5, True)


def test_the_level_adapts(guardians):
    m = Master(Painter(), guardians)
    m.adapt(True), m.adapt(True)
    assert m.level == 2
    m.adapt(False)
    assert m.level == 1 and evening(0.5, True, guardians) > evening(0.5, False, guardians)


def test_the_story_is_checked():
    w = ("red", "ring", ("top", "left"))
    assert honest("The hero holds the red ring.", True, w) and not honest("The hero holds a sword.", True, w) and not honest("The red ring is his!", False, w)
