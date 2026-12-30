"""Tests of the rule for language models."""

import pytest
import torch
from scaling import Model, letters, rule, train, weights

torch.set_num_threads(2)
TEXT, SECRET, KINDS = letters()


def test_the_rule_is_found():
    n = [10, 100, 1000]
    assert rule(n, [1.2 + 4 / v**0.3 for v in n], 1.2) == pytest.approx((4, 0.3))


def test_weights():
    assert weights(Model(KINDS, 8)) == KINDS * 16 + (256 * 8 + 8) + (8 * 8 + 8) + (8 * KINDS + KINDS)


def test_larger_and_longer_is_better():
    small, more, large = (train(Model(KINDS, s), TEXT, SECRET, k) for s, k in ((16, 100), (16, 500), (128, 500)))
    assert large < more < small
