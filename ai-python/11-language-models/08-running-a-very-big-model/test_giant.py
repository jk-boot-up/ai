"""Tests of the plan and of the rehearsal."""

import pytest
import torch
from giant import BIG, GIANT, SMALL, Chip, chips, for_notes, for_weights, one_after_the_other, one_floor, pace, queue, side_by_side


def test_memory():
    assert for_weights(SMALL, 16) == 16 and for_weights(BIG, 4) == 35
    assert for_notes(SMALL, 1000, 1) == pytest.approx(2 * 32 * 1024 * 1000 * 2 / 1e9) and for_notes(BIG, 10, 6) == pytest.approx(6 * for_notes(BIG, 10, 1))


def test_chips():
    assert chips(SMALL, 4, 1000, 1) == 1 and chips(BIG, 16, 1000, 1) == 2 and chips(GIANT, 8, 1000, 1) == 16


def test_only_working_weights_slow_it_down():
    assert pace(GIANT, 8, 1000) > pace(BIG, 8, 1000) > pace(BIG, 16, 1000)


@pytest.mark.parametrize("n", [1, 2, 4])
def test_divided_work_gives_the_same_result(n):
    x, floors = torch.randn(2, 16), [(torch.randn(16, 32) / 8, torch.randn(32, 16) / 8) for _ in range(4)]
    want = x
    for f in floors:
        want = one_floor(want, *f)
    y = x
    for f in floors:
        y = side_by_side(y, *f, [Chip() for _ in range(n)])
    assert torch.allclose(y, want, atol=1e-4) and torch.allclose(one_after_the_other(x, floors, [Chip() for _ in range(n)]), want, atol=1e-4)


def test_the_queue():
    assert queue([5, 1, 1, 1], 2, False) == (6, 8 / 12) and queue([5, 1, 1, 1], 2, True) == (5, 8 / 10)
