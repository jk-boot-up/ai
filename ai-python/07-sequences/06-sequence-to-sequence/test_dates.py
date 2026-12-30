"""Tests of the translator."""

import datetime

import pytest
import torch
from dates import BEGIN, END, FILL, Translator, learn, numbers, pairs, right, ways


def test_ways():
    assert ways(datetime.date(2026, 5, 1))[:2] == ["1 may 2026", "may 1, 2026"]


def test_numbers():
    t = numbers(["12", "1"], begin=True)
    assert t.shape == (2, 4) and t[1].tolist() == [BEGIN, 4, END, FILL]


def test_the_filling_does_not_change_the_thought():
    net = Translator(16)
    alone, together = net.think(numbers(["1.1.2000"])), net.think(numbers(["1.1.2000", "september 30, 2000"]))
    assert alone[0, 0].tolist() == pytest.approx(together[0, 0].tolist(), abs=1e-5)


def test_it_learns_dates():
    torch.set_num_threads(1)
    net = Translator()
    h = learn(net, pairs(4000, 0), rounds=6)
    assert h[-1] < h[0] / 3 and right(net, pairs(200, 1)) > 0.5
