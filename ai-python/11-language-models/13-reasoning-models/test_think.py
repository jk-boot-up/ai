"""Tests of thinking and rewards."""

import torch
from think import LONG, Model, after, answer, final, notes, read, reward, right, solution, written

torch.set_num_threads(2)


def test_notes_lead_to_the_answer():
    q = [7, 5, 9, 1, 0, 6]
    assert notes(q) == [2, 1, 2, 2, 8] and solution(q) == 8 and final(written(q, True)) == final(written(q, False)) == 8


def test_nonsense_gets_nothing():
    q = [3, 3, 3, 3, 3, 3, 1]
    assert final([*q, 4, 5, 6]) is None and final([*q, 2]) is None and final([*q, 2, 2, 0]) is None


def test_the_shape_of_answers():
    x = answer(Model(), [[1, 2, 3, 4, 5, 6]] * 10)
    assert x.shape == (10, LONG) and (after(x).sum(1) >= 1).all() and (x[:, :7] == torch.tensor([4, 5, 6, 7, 8, 9, 1])).all()


def test_with_rewards_it_begins_to_think():
    m = Model(seed=1)
    read(m, 0.4, 900, 0.15)
    before = right(m)
    after_ = right(reward(m, 25)[0])
    assert after_[0] > before[0] + 0.2 and after_[1] > before[1] + 0.2
