"""Tests of the crew. They really start several programs."""

from pathlib import Path

from crew import alone, apart, count_off, network, off, result, start, train


def test_everybody_knows_the_sum(tmp_path):
    assert start(count_off, 2, str(tmp_path)) and [Path(tmp_path, f"count{i}").read_text() for i in (0, 1)] == ["10 30", "20 30"]


def test_together_is_the_same_as_alone(tmp_path):
    assert start(train, 2, str(tmp_path), 20, None)
    a, b = result(str(tmp_path), 0), result(str(tmp_path), 1)
    assert apart(a, b) == 0 and apart(a, alone(20)) < 1e-5 and off(a) < off(network())


def test_a_fall_and_a_new_start(tmp_path):
    assert not start(train, 2, str(tmp_path), 30, 25) and Path(tmp_path, "saved.pt").exists()
    assert start(train, 2, str(tmp_path), 30, None) and Path(tmp_path, "began0").read_text() == "20" and apart(result(str(tmp_path)), alone(30)) < 1e-5
