"""Tests of both translators."""

import random

import pytest
import torch
from looking_back import ENGLISH, Translator, learn, pairs, right, sentence, table


def test_the_order_changes():
    a, b = sentence(random.Random(0), 1)
    assert len(a) == len(b) == 8 and b[0] in ("heute", "oft") and a[-1] in ("today", "often")


def test_the_shares():
    net = Translator(True)
    x = [["the", "dog", "sees", "the", "tree", "today"], ["the", "dog"]]
    _, looks = net.translate(x, 3)
    assert looks.sum(2).flatten().tolist() == pytest.approx([1] * 6) and looks[1, :, 2:].max() == 0
    assert table(x, ENGLISH).shape == (2, 6)


def test_looking_back_helps():
    torch.set_num_threads(1)
    data, new, marks = pairs(1500, (0, 1, 2), 0), pairs(150, (2,), 1), []
    for look in (False, True):
        net = Translator(look)
        learn(net, data, rounds=6)
        marks.append(right(net, new))
    assert marks[1] > marks[0]
