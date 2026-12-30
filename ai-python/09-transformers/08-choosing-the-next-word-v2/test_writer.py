"""Tests of cutting and writing."""

import pytest
import torch
from writer import Writer, cut, write

POINTS = torch.tensor([[2.0, 1.0, 0.0, -3.0], [0.0, 0.0, 9.0, 0.0]])


@pytest.mark.parametrize("how", [{}, {"warmth": 0.0}, {"k": 2}, {"share": 0.8}, {"warmth": 2.0, "k": 3, "share": 0.5}])
def test_chances_add_up(how):
    assert torch.allclose(cut(POINTS, **how).sum(1), torch.ones(2))


def test_what_is_left_over():
    assert (cut(POINTS, k=2)[0] > 0).tolist() == [True, True, False, False]
    assert (cut(POINTS, share=0.8) > 0).sum(1).tolist() == [2, 1]
    assert cut(POINTS, warmth=0.0).tolist() == [[1, 0, 0, 0], [0, 0, 1, 0]]


def test_cold_writing_is_always_the_same():
    s = write(Writer(), "one day", 5, warmth=0.0)
    assert len(set(s)) == 1
    assert len(set(write(Writer(), "one day", 5, warmth=1.0))) == 5
