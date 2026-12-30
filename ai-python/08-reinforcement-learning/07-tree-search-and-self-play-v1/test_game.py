"""Tests of the game, the learner and the search."""

import random

import pytest
from game import EMPTY, Learner, match, moves, put, think, turn, winner


def test_the_rules():
    assert winner("XXX.OO...") == "X" and winner("XOXXOOOXX") == "draw" and winner(EMPTY) is None
    assert turn("X........") == "O" and put("X........", 4) == "X...O...."


@pytest.fixture(scope="module")
def learner():
    p = Learner()
    p.play_against_yourself(12_000)
    return p


def test_it_never_loses(learner):
    r = random.Random(0)

    def chance(b):
        return r.choice(moves(b))
    assert match(learner.choose, chance, 200)[2] == 0 and match(chance, learner.choose, 200)[0] == 0


@pytest.mark.parametrize("b, best", [("XX.OO....", 2), ("X.XOO....", 1), ("XX..O....", 2), ("OO.XX...X", 2)])
def test_the_search_sees_a_win_or_a_threat(b, best):
    move, visits = think(b, 500, random.Random(0))
    assert move == best and sum(visits.values()) == 500
