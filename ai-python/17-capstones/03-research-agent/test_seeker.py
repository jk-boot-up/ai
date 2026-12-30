"""Tests of the agent in the library. They use the recorded answers."""

from seeker import LIBRARY, Note, check, compare, find, read, research, write


def test_the_right_paper_is_found():
    assert 0 in find("How tall is the lighthouse, in metres?")


def test_every_note_stands_in_its_paper():
    findings, did = research()
    assert did["notes"] >= 6
    for f in findings.values():
        assert all(n.sentence in LIBRARY[n.source]["text"] and n.value for n in f.notes)


def test_whoever_was_there_counts_more():
    f = compare([Note("height", "52 metres", "", 1), Note("height", "41 metres", "", 0)])
    assert f.best == "41 metres" and f.against[0].source == 1


def test_the_bird_book_says_nothing_about_the_height():
    assert read("height", 7) is None


def test_the_check_finds_forgeries():
    good, bad, none = "The lighthouse is 41 metres tall [1].", "The lighthouse is 45 metres tall [1].", "The lighthouse is very beautiful."
    assert [check(s)[0][1].split(":")[0] for s in (good, bad, none)] == ["proved", "not in the source", "no source"]


def test_the_report_is_proved():
    assert sum(v == "proved" for _, v in check(write(research()[0]))) >= 3
