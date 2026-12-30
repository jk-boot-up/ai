"""Tests of the diary."""

from diary import MONDAY, Assistant, Diary, ShortMemory, notice, score


def test_notice():
    assert notice("Hi, MY NAME IS Olga, and I live in Rome") == [("name", "Olga"), ("town", "Rome")] and notice("It is raining.") == []


def test_short_memory_forgets_the_beginning():
    m = ShortMemory(2)
    for s in ("My name is Olga.", "Hm.", "Well."):
        m.hear(s)
    assert m.knows("name") is None and len(m.said) == 2


def test_diary_survives_a_restart(tmp_path):
    a = Assistant(Diary(tmp_path / "d.json"))
    for s in MONDAY:
        a.hear(s)
    assert score(Assistant(Diary(tmp_path / "d.json"))) == 5 > score(Assistant())


def test_new_replaces_old_but_old_is_kept(tmp_path):
    d = Diary(tmp_path / "d.json")
    for town in ("Rome", "Rome", "Oslo"):
        d.write("town", town, "Monday")
    assert d.knows("town") == "Oslo" and [e["value"] for e in d.facts["town"]] == ["Rome", "Oslo"]


def test_forgetting_is_complete(tmp_path):
    d = Diary(tmp_path / "d.json")
    d.write("allergy", "nuts", "Monday")
    d.forget("allergy")
    d.forget("allergy")
    assert Diary(tmp_path / "d.json").knows("allergy") is None and "nuts" not in (tmp_path / "d.json").read_text()
