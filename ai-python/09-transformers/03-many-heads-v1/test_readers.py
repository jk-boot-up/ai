"""Tests of several readers, also against PyTorch."""

import numpy as np
import pytest
import torch
from readers import describe, many_heads, three_readers


@pytest.mark.parametrize("heads", [1, 2, 4])
def test_the_same_as_pytorch(heads):
    rng = np.random.default_rng(0)
    X, Q, K, V, O = rng.normal(size=(5, 8)), *(rng.normal(size=(8, 8)) for _ in range(4))
    theirs = torch.nn.MultiheadAttention(8, heads, bias=False, batch_first=True, dtype=torch.float64)
    with torch.no_grad():
        theirs.in_proj_weight.copy_(torch.tensor(np.concatenate([Q.T, K.T, V.T])))
        theirs.out_proj.weight.copy_(torch.tensor(O.T))
        x = torch.tensor(X)[None]
        out, s = theirs(x, x, x, average_attn_weights=False)
    ours, shares = many_heads(X, Q, K, V, O, heads)
    assert ours == pytest.approx(out[0].numpy()) and shares == pytest.approx(s[0].numpy())


def test_the_three_readers():
    words = "a small dog bites the old man".split()
    X = describe(" ".join(words))
    Q, K = three_readers()
    _, s = many_heads(X, Q, K, np.eye(X.shape[1], Q.shape[1]), np.eye(Q.shape[1]), 3)
    look = [[words[int(r.argmax())] for r in t] for t in s]
    assert look[0] == ["a", "a", "small", "dog", "bites", "the", "old"]
    assert look[1][1] == "dog" and look[1][5] == "man" and set(look[2]) == {"bites"}
