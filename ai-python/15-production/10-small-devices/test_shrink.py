"""Tests of the shrinking."""

import pytest
from shrink import digits, exam, learn, network, on_a_phone, pack, round_off, weights


@pytest.fixture(scope="module")
def ready():
    d = digits()
    return d, learn(network(64, 64, 10), *d[:2], rounds=150)


def test_the_file_gives_the_same_answers(ready, tmp_path):
    (_, _, tx, ty), net = ready
    assert exam(pack(net, tmp_path / "a.onnx"), tx, ty) == pytest.approx(float((net(tx).argmax(1) == ty).float().mean()))


def test_rounding_off_makes_it_smaller_and_hardly_worse(ready, tmp_path):
    (x, _, tx, ty), net = ready
    f = pack(net, tmp_path / "a.onnx")
    s = round_off(f, x)
    assert s.stat().st_size < f.stat().st_size / 2 and exam(s, tx, ty) > exam(f, tx, ty) - 0.02


def test_a_pupil_learns_from_the_teacher_alone(ready):
    (x, y, tx, ty), net = ready
    pupil = learn(network(64, 16, 10), x, y * 0, net, 150)                    # the right answers are hidden from it
    assert float((pupil(tx).argmax(1) == ty).float().mean()) > 0.9 and weights(pupil) < weights(net) / 3


def test_the_telephone():
    assert on_a_phone(8, 4) == (4.0, False, 12.5) and on_a_phone(4, 4)[1] and on_a_phone(1, 8)[2] == 50
