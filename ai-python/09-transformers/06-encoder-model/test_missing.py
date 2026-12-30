"""Tests of the gaps and the encoder."""

import random

import pytest
import torch
from missing import LONG, NUMBER, Encoder, fill, learn, right, sentence, table, with_gaps


def test_gaps():
    x = table([sentence(random.Random(i)) for i in range(50)])
    z, y = with_gaps(x, 0.3, torch.Generator().manual_seed(0))
    gap = y != -100
    assert x.shape == (50, LONG) and (z[gap] == NUMBER["<gap>"]).all() and (y[gap] == x[gap]).all() and (z[~gap] == x[~gap]).all() and (x[gap] != 0).all()


@pytest.mark.parametrize("only_back", [False, True])
def test_who_sees_what(only_back):
    net = Encoder(only_back=only_back)
    a, b = (table([s.split()]) for s in ("the cat eats milk", "the cat eats hay"))
    with torch.no_grad():
        assert torch.allclose(net.meaning(a)[0, 0], net.meaning(b)[0, 0], atol=1e-5) == only_back


def test_filling_does_not_count():
    net = Encoder()
    x = table([["the", "cat"]])
    with torch.no_grad():
        assert torch.allclose(net.meaning(x)[0, :2], net.meaning(x[:, :2])[0], atol=1e-4)


def test_it_learns():
    torch.set_num_threads(1)
    net = Encoder()
    learn(net, 300)
    assert right(net, 0, 200) > 0.95 and fill(net, "the ___ often barks loudly")[0][0] == "dog"
