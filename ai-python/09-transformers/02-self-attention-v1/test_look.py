"""Tests of looking at each other, also against PyTorch."""

import numpy as np
import pytest
import torch
from look import alike, numbers, self_attention, simple

RNG = np.random.default_rng(0)
X, Q, K, V = RNG.normal(size=(5, 4)), *(RNG.normal(size=(4, 3)) for _ in range(3))


@pytest.mark.parametrize("back", [False, True])
def test_the_same_as_pytorch(back):
    q, k, v = (torch.tensor(X @ T)[None] for T in (Q, K, V))
    theirs = torch.nn.functional.scaled_dot_product_attention(q, k, v, is_causal=back)[0]
    assert self_attention(X, Q, K, V, back)[0] == pytest.approx(theirs.numpy())


def test_the_future_changes_nothing():
    Z = X.copy()
    Z[3:] = 9
    assert self_attention(X, Q, K, V, True)[0][:3] == pytest.approx(self_attention(Z, Q, K, V, True)[0][:3])


def test_mixing_the_words_mixes_the_answers():
    mix = RNG.permutation(5)
    assert self_attention(X[mix], Q, K, V)[0] == pytest.approx(self_attention(X, Q, K, V)[0][mix])


def test_the_two_banks_move_apart():
    a, b = (self_attention(numbers(s), *simple())[0][s.split().index("bank")] for s in ("river bank", "money bank"))
    assert alike(a, b) < 0.8 and a[1] > a[0] and b[0] > b[1]
