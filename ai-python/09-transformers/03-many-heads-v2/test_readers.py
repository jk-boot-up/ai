"""Tests of the trained readers."""

import torch
from readers import Readers, cards, learn, right


def test_the_questions():
    x, y = cards(50, seed=3)
    n = 7
    for t in range(16):
        c = x[n, t, 0]
        first = next(i for i in range(16) if x[n, i, 0] == c)
        assert y[n, t, 1] == x[n, first, 1] and y[n, t, 2] == x[n, 0, 0] and y[n, t, 0] == x[n, max(t - 1, 0), 1]


def test_the_number_of_weights_stays_the_same():
    assert len({sum(p.numel() for p in Readers(h).parameters()) for h in (1, 2, 4, 8)}) == 1


def test_a_sleeping_head_changes_the_answer():
    net, (x, _) = Readers(4), cards(2)
    a = net(x)[0]
    net.asleep = {2}
    assert not torch.allclose(a, net(x)[0])


def test_more_readers_help():
    torch.set_num_threads(1)
    marks = []
    for h in (1, 4):
        net = Readers(h)
        learn(net, 250)
        marks.append(sum(right(net)) / 3)
    assert marks[1] > marks[0]
