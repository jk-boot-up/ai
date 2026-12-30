"""Tests of the library form."""

import pytest
import torch
from torch import nn
from window import chain, learn_window, out_size, photo, sees


@pytest.mark.parametrize("window, stride, edge, gap", [(3, 1, 0, 1), (5, 2, 2, 1), (3, 3, 1, 2), (1, 1, 0, 1)])
def test_the_size(window, stride, edge, gap):
    layer = nn.Conv2d(1, 1, window, stride, edge, gap)
    assert layer(torch.zeros(1, 1, 31, 40)).shape[2:] == (out_size(31, window, stride, edge, gap), out_size(40, window, stride, edge, gap))


def test_the_secret_is_found():
    grey = photo().mean(1, keepdim=True)
    secret = torch.tensor([[0.0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    found, loss = learn_window(grey, nn.functional.conv2d(grey, secret[None, None]), 600)
    assert loss < 0.01 and found[1, 1] > 3


def test_how_far_it_sees():
    assert [sees(chain(n)) for n in (1, 2, 3)] == [3, 5, 7] and sees(chain(3, shrink=True)) > 12
