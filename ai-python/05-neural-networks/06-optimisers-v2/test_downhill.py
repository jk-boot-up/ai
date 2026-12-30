"""Tests of the race."""

import pytest
import torch
from downhill import WAYS, digits, learn, schedule


@pytest.fixture(scope="module")
def data():
    return digits()


def test_the_exam_is_kept_apart(data):
    assert len(data[0]) == 1297 and len(data[2]) == 500 and data[0].max() == 1


@pytest.mark.parametrize("name, rate", [("plain steps", 0.05), ("rolling ball", 0.05), ("Adam", 0.003), ("AdamW", 0.003)])
def test_everybody_learns(data, name, rate):
    history, right = learn(name, rate, data)
    assert history[-1] < history[0] and right > 0.85


def test_the_plan():
    way = WAYS["plain steps"]([torch.zeros(1, requires_grad=True)], 1.0)
    plan, sizes = schedule(way, 20, 5), []
    for _ in range(20):
        sizes.append(way.param_groups[0]["lr"])
        way.step()
        plan.step()
    assert sizes[0] == pytest.approx(0.2) and max(sizes) == 1 and sizes[-1] < 0.03
