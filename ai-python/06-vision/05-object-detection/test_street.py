"""Tests of the parts and of the finder."""

import pytest
import torch
from street import CELLS, Finder, answers, boxes_of, check, learn, only_the_best, overlap, street


def test_overlap():
    a = torch.tensor([[5.0, 5, 10, 10]])
    b = torch.tensor([[5.0, 5, 10, 10], [10, 5, 10, 10], [50, 50, 4, 4]])
    assert overlap(a, b)[0].tolist() == pytest.approx([1, 1 / 3, 0])


def test_the_right_answers_give_back_the_boxes():
    _, boxes = street(20, 3)
    for t, true in zip(answers(boxes), boxes, strict=True):
        out = torch.cat([(t[:1] * 2 - 1) * 20, t[1:].clamp(1e-6, 1 - 1e-6).logit()])
        got, _ = boxes_of(out, 0.5)
        assert len(got) == len(true) and overlap(got, true).max(1).values.min() > 0.99


def test_only_the_surest_box_stays():
    b = torch.tensor([[5.0, 5, 10, 10], [6, 5, 10, 10], [40, 40, 10, 10]])
    assert only_the_best(b, torch.tensor([0.6, 0.9, 0.7])) == [1, 2]


def test_it_finds_cars():
    net = Finder()
    assert net(torch.zeros(2, 1, 48, 48)).shape == (2, 5, CELLS, CELLS)
    learn(net, *street(800, 0), rounds=10)
    good, got = check(net, *street(100, 1))
    assert good > 0.75 and got > 0.75
