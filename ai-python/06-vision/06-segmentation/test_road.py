"""Tests of the painter."""

import pytest
import torch
from road import OnlyLight, Painter, border, drive, fit, learn, paint


def test_the_photos():
    X, Y = drive(10, 0)
    assert X.shape == Y.shape == (10, 1, 32, 32) and set(Y.unique().tolist()) == {0, 1} and 0.1 < Y.mean() < 0.6


def test_fit():
    a = torch.tensor([[True, True, False, False]])
    assert fit(a, torch.tensor([[0.0, 1, 1, 0]])) == pytest.approx(1 / 3) and fit(a, a.float()) == 1


def test_the_border_is_thin():
    t = torch.zeros(1, 1, 9, 9)
    t[..., 5:] = 1
    assert border(t)[0, 0, 4].nonzero().flatten().tolist() == [4, 5]


def test_the_answer_is_as_large_as_the_photo():
    assert Painter()(torch.zeros(2, 1, 32, 32)).shape == (2, 1, 32, 32)


def test_seeing_the_whole_helps():
    data, (X_new, Y_new), marks = drive(200, 0), drive(60, 1), []
    for net in (OnlyLight(), Painter()):
        learn(net, *data, rounds=4)
        marks.append(fit(paint(net, X_new), Y_new))
    assert marks[1] > 0.75 and marks[1] > marks[0] + 0.15
