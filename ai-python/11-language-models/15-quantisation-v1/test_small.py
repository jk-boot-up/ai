"""Tests of the ladder."""

import numpy as np
import pytest
from small import Reader, back, ladder, multiply, pack, unpack

W = np.random.default_rng(0).normal(size=(7, 9))


@pytest.mark.parametrize("bits", [2, 3, 4, 8])
def test_nobody_is_further_away_than_half_a_step(bits):
    q, step = ladder(W, bits)
    assert (np.abs(back(q, step) - W) <= step / 2 + 1e-12).all() and np.abs(q).max() == 2 ** (bits - 1) - 1


@pytest.mark.parametrize("shape", [(3, 4), (3, 5), (1, 1)])
def test_packing(shape):
    q = np.random.default_rng(1).integers(-7, 8, shape).astype(np.int8)
    assert (unpack(pack(q), shape) == q).all() and pack(q).nbytes == (q.size + 1) // 2


def test_multiplying_with_whole_numbers():
    x = np.random.default_rng(2).normal(size=(5, 9))
    assert multiply(x, *ladder(W, 8)) == pytest.approx(x @ W.T, abs=0.08)


def test_the_model_survives_it():
    net = Reader()
    assert net.right() > 0.93 and net.coarse(8) > net.right() - 0.01 and net.coarse(2) < net.coarse(4) and net.whole_numbers() > net.right() - 0.015
