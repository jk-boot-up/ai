"""Tests of the building blocks."""

import pytest
import torch
from tensors import Block, Network, best_device, learn, memory, same_box, sizes


def test_a_view_shares_and_a_copy_does_not():
    a = torch.zeros(4, 6)
    assert same_box(a, a.view(24)) and same_box(a, a.T) and same_box(a, a[1:]) and not same_box(a, a.clone())


def test_memory():
    assert memory(torch.zeros(10, 10)) == 400 and memory(torch.zeros(10, dtype=torch.int8)) == 10


def test_a_block_that_does_nothing_passes_everything_on():
    b = Block(4)
    for p in b.parameters():
        torch.nn.init.zeros_(p)
    x = torch.randn(3, 4)
    assert torch.equal(b(x), x)


def test_all_weights_are_found():
    net = Network(8, 16, 3, 2)
    assert dict(sizes(net))["blocks"] == 3 * (16 * 32 + 32 + 32 * 16 + 16)
    assert net(torch.zeros(5, 8)).shape == (5, 2)


def test_both_chips_agree():
    here, there = learn(torch.device("cpu"), 20), learn(best_device(), 20)
    assert here[-1] < here[0] and there == pytest.approx(here, abs=0.02)
