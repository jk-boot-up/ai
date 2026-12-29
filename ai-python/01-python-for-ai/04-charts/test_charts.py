"""Tests of the honesty of bars, of the boxes of a histogram, and of the files."""

import pytest
from charts import bar_heights, exaggeration, histogram, save_bars, save_line


def test_an_axis_from_zero_is_honest():
    assert exaggeration(150, 156, 0) == 1
    assert bar_heights([150, 156], 0) == [150, 156]


def test_a_cut_axis_blows_the_difference_up():
    assert exaggeration(150, 156, 145) == pytest.approx((11 / 5) / (156 / 150))
    assert exaggeration(150, 156, 150) == float("inf")


def test_histogram_counts_each_value_once():
    assert histogram([0, 1, 1.9, 2, 5.9], 0, 2, 3) == [3, 1, 1]
    assert sum(histogram(list(range(100)), 0, 10, 10)) == 100


def test_histogram_leaves_out_what_lies_outside():
    assert histogram([-1, 6, 100], 0, 2, 3) == [0, 0, 0]


def test_files_are_real_pictures(tmp_path):
    save_line(["Jan", "Feb"], [1, 2], tmp_path / "a.png")
    save_bars(["a", "b"], [1, 2], 0, tmp_path / "b.png")
    for name in ("a.png", "b.png"):
        assert (tmp_path / name).read_bytes().startswith(b"\x89PNG")
