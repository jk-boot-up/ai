"""Tests of the trained lookers."""

import random

import torch
from look import THINGS, Looker, learn, riddle, right, table


def test_the_riddles():
    r = random.Random(0)
    for _ in range(50):
        s, i = riddle(r)
        assert s[i] in THINGS and len(s) == 13 and s[9] == "it"
        first = s[i + 1] == "does"
        assert first == (s[-1] == "large")


def test_shares_add_up():
    _, seen = Looker()(table([riddle(random.Random(0))[0]]))
    assert all(torch.allclose(a.sum(2), torch.ones(1, 13), atol=1e-5) for a in seen)


def test_it_learns():
    torch.set_num_threads(1)
    net = Looker()
    learn(net, 300)
    assert right(net, 200) > 0.95
