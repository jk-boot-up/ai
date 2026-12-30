"""Tests of the rules, the search and the school."""

import random

import pytest
import torch
from game import EMPTY, LINES, WIDTH, Brain, drop, ended, match, mirror, moves, school, think


def board(*columns):
    b = EMPTY
    for c in columns:
        b = drop(b, c)
    return b


def test_the_rules():
    assert len(LINES) == 24 and ended(EMPTY) is None
    assert ended(board(0, 1, 0, 1, 0)) == -1 and board(2)[14] == -1
    assert moves(board(0, 0, 0, 0)) == [1, 2, 3]


def test_the_search_finds_a_win_without_any_training():
    p = think(Brain(), board(0, 1, 0, 1), 60)
    assert p.index(max(p)) == 0 and sum(p) == pytest.approx(1)


def test_mirror():
    b, p, _ = mirror((board(0), [0.4, 0.3, 0.2, 0.1], 1.0))
    assert b == board(3) and p == [0.1, 0.2, 0.3, 0.4]


def test_it_teaches_itself():
    torch.set_num_threads(1)
    brain, r = Brain(), random.Random(0)
    school(brain, 4)
    won, _, _ = match(lambda b: max(moves(b), key=lambda c: brain.guess(b)[0][c]), lambda b: r.choice(moves(b)), 60)
    assert won > 45 and len(brain.guess(EMPTY)[0]) == WIDTH
