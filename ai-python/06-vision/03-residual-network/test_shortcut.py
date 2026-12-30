"""Tests of the shortcut."""

import torch
from shortcut import Block, Deep, digits, learn, leave_out, right


def test_an_empty_block_passes_everything_on():
    b = Block(4, True).eval()
    torch.nn.init.zeros_(b.two.weight)
    x = torch.rand(2, 4, 5, 5)
    assert torch.equal(b(x), x)


def test_the_blame_reaches_the_first_layer():
    X, y, *_ = digits()
    size = {}
    for s in (False, True):
        net = Deep(20, s)
        torch.nn.functional.cross_entropy(net(X[:64]), y[:64]).backward()
        assert net.enter[0].weight.grad.norm() > 0
        size[s] = sum(p.numel() for p in net.parameters())
    assert size[False] == size[True]


def test_deep_works_only_with_shortcuts():
    X, y, X_new, y_new = digits()
    marks = {}
    for s in (False, True):
        net = Deep(16, s)
        learn(net, X, y, rounds=4)
        marks[s] = right(net, X_new, y_new)
        if s:
            n = len(net.blocks)
            leave_out(net, 1, X_new, y_new)
            assert len(net.blocks) == n
    assert marks[True] > 0.85 and marks[True] > marks[False] + 0.2
