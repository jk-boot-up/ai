"""Tests of the learned points."""

import pytest
import torch
from words import Points, texts


def test_meetings():
    p = Points([["a", "b", "c"]])
    assert sorted(map(tuple, p.meetings([["a", "b", "c"]], 1).tolist())) == [(0, 1), (1, 0), (1, 2), (2, 1)]


def test_the_loss_at_the_start():
    p = Points([["a", "b", "c"]])
    loss = p.loss(torch.tensor([0]), torch.tensor([1]), torch.tensor([[2, 2]]))
    assert loss.item() == pytest.approx(3 * 0.6931, abs=1e-3)


def test_words_find_their_group():
    s = texts(1500)
    p = Points(s)
    before = p.tidy()
    history = p.learn(s, 4)
    assert history[-1] < history[0] and p.tidy() > max(0.7, before + 0.3)
