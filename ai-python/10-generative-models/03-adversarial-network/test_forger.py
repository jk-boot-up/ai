"""Tests of the duel."""

import torch
from forger import Judge, digits, duel, expert, forger, paint

torch.set_num_threads(1)
X, Y, _, _ = digits()


def test_the_same_dice_give_the_same_forgery():
    f = forger()
    a, b = paint(f, 5, 1), paint(f, 5, 1)
    assert torch.equal(a, b) and a.shape == (5, 64) and a.min() >= 0 and a.max() <= 1


def test_the_expert_learns_first_and_then_the_forger():
    f, e, j = forger(), expert(), Judge(X, Y)
    before = j.report(paint(f, 300))[0]
    h = duel(f, e, X, 1500, judge=j)
    assert before == 0 and h[-1][2] > 0.15 and h[-1][3] >= 3
