"""Tests of the library form."""

import torch
from team import digits, doubts, learn, reader, right


def test_in_the_exam_the_answer_is_always_the_same():
    net = reader("batch", 0.5)
    x = digits()[0][:4]
    net.eval()
    assert torch.equal(net(x), net(x))
    net.train()
    assert not torch.equal(net(x), net(x))


def test_a_deep_team_needs_a_norm():
    X, y, X_new, y_new = digits()
    marks = {}
    for norm in ("none", "batch"):
        net = reader(norm, depth=10, width=64)
        learn(net, X, y, rounds=15, rate=0.01)
        marks[norm] = right(net, X_new, y_new)
    assert marks["batch"] > 0.7 > 0.4 > marks["none"]


def test_doubts():
    X, y, X_new, _ = digits()
    net = reader("batch", 0.4)
    learn(net, X, y, rounds=15)
    share, wins = doubts(net, X_new[0], 50)
    assert 0 < share <= 1 and wins >= 0.1
