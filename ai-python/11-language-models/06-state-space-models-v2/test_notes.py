"""Tests of the choosy reader."""

import torch
from notes import Notes, Reader, diary, learn, right, size_of_notes

torch.set_num_threads(2)


def test_the_diary():
    x, y = diary(50, 24)
    for row, a in zip(x.tolist(), y.tolist(), strict=True):
        assert [row[i + 1] for i, v in enumerate(row) if v == 16] == a


def test_a_part_after_the_other():
    m, (x, _) = Reader(), diary(3, 30)
    with torch.no_grad():
        _, s = m(x[:, :11])
        assert torch.allclose(m(x)[0], m(x[:, 11:], s)[0], atol=1e-5)


def test_the_note_never_grows():
    m = Reader()
    assert size_of_notes(m(diary(1, 20)[0])[1]) == size_of_notes(m(diary(1, 90)[0])[1])


def test_a_closed_gate_keeps_the_note():
    n = Notes(4, True)
    n.gate.weight.data.zero_()
    n.speed.data.fill_(-40)
    h = torch.randn(2, 4)
    assert torch.allclose(n(torch.randn(2, 6, 4), h)[1], h, atol=1e-4)


def test_choosing_is_better():
    marks = []
    for choosy in (False, True):
        m = Reader(choosy)
        learn(m, 300)
        marks.append(right(m, 24))
    assert marks[1] > marks[0] + 0.05
