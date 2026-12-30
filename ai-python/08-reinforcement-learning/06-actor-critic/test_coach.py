"""Tests of the coach and the team."""

import pytest
import torch
from coach import Poles, Team, better_than_expected, learn, play


def test_no_surprise_if_the_coach_is_right():
    said = torch.tensor([[3.0], [2.0], [1.0]])
    g = better_than_expected(said, said[-1], torch.tensor([[0.0], [0], [1]]), torch.tensor([[0.0], [0], [1]]), torch.tensor([[2.0], [1], [9]]), 1.0)
    assert g.flatten().tolist() == [0, 0, 0]


def test_a_new_game_does_not_mix_with_the_old_one():
    said, zero = torch.zeros(2, 1), torch.zeros(2, 1)
    over = torch.tensor([[1.0], [0]])
    g = better_than_expected(said, said[-1], zero, over, torch.tensor([[0.0], [5]]), 1.0, 1.0)
    assert g.flatten().tolist() == pytest.approx([1, 6])


def test_what_is_kept():
    k = play(Team(), Poles(4), 10)
    assert k["s"].shape == (10, 4, 4) and k["a"].shape == (10, 4) and (k["over"] >= k["fell"]).all()


def test_they_learn():
    torch.set_num_threads(1)
    assert max(learn(Team(), 15)) > 150
