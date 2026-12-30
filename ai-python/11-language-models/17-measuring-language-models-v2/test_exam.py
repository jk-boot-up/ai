"""Tests of the exam for language models."""

import random

import pytest
import torch
from exam import NUMBER, Writer, average_surprise, by_kind, chance_of_luck, exam, free_writing, learn, surprises, take, tale

torch.set_num_threads(2)


def test_the_paper():
    for good, bad, _ in exam(100):
        a, b = good.split(), bad.split()
        assert a[:-1] == b[:-1] and a[-1] != b[-1] and all(w in NUMBER for w in a + b)


def test_surprises_do_not_depend_on_the_filling():
    n = Writer()
    a = surprises(n, ["mia was sad ."])
    assert torch.allclose(a, surprises(n, ["mia was sad .", "one day mia went to the park ."])[:1], atol=1e-4)


def test_luck():
    a = torch.tensor([True] * 10 + [False] * 10)
    assert chance_of_luck(a, a) == 1 and chance_of_luck(~a, a) == 1 and chance_of_luck(torch.zeros(10, dtype=bool), torch.ones(10, dtype=bool)) == pytest.approx(2 / 1024)


def test_a_trained_model_passes():
    r = random.Random(0)
    n, paper = Writer(), exam(100)
    before = average_surprise(n, [tale(r)])
    learn(n, [tale(r) for _ in range(600)], 250)
    assert take(n, paper).float().mean() > 0.75 and average_surprise(n, [tale(r)]) < before and len(by_kind(take(n, paper), paper)) == 4 and 0 <= free_writing(n, 10) <= 1
