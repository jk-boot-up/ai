"""Tests of the memory. They use the recorded answers."""

from memory import MONDAY, WORTH, Memory, score, take_note


def fill(file) -> Memory:
    m = Memory(file)
    for s in MONDAY:
        m.hear(s, "Monday")
    return m


def test_the_model_sees_what_matters():
    assert sum((take_note(s) is not None) == w for s, w in zip(MONDAY, WORTH, strict=True)) >= 7


def test_it_survives_a_restart(tmp_path):
    n = len(fill(tmp_path / "m.db").all())
    assert len(Memory(tmp_path / "m.db").all()) == n > 4


def test_an_empty_memory_finds_nothing():
    assert Memory(":memory:").search("Where is the house?") == [] and score(Memory(":memory:")) <= 1


def test_questions_are_answered():
    assert score(fill(":memory:")) >= 4


def test_the_new_replaces_the_old():
    m = fill(":memory:")
    n = len(m.all())
    assert "Bergen" in m.hear("We have sold the house, and moved to Porto.", "later")[0] and len(m.all()) == n
