"""Tests of the scissors."""

import pytest
from manual import MANUAL, QUESTIONS, Search, by_length, by_sentences, by_topic, complete, grade, sentences, words


def test_nothing_gets_lost():
    flat = " ".join(MANUAL.split())
    assert "".join(by_length(MANUAL)) == flat and " ".join(by_sentences(MANUAL)) == " ".join(sentences(MANUAL)) == flat


def test_overlap_is_in_both():
    p = by_length(MANUAL, 200, 80)
    assert all(a[-80:] == b[:80] for a, b in zip(p[:-1], p[1:], strict=True))


@pytest.mark.parametrize("letters", [150, 200, 400])
def test_no_sentence_is_cut(letters):
    assert all(p.endswith((".", "?", "!")) or "# " in p for p in by_sentences(MANUAL, letters)) and all(p.endswith(".") for p in by_topic(MANUAL, letters))


def test_each_part_keeps_its_heading():
    assert sum(p.startswith("Removing limescale: ") for p in by_topic(MANUAL, 150)) > 1


def test_every_answer_is_really_in_the_manual():
    assert all(complete(MANUAL, needed) for _, needed in QUESTIONS) and grade([MANUAL]) == len(QUESTIONS)


def test_topics_beat_the_scissors():
    assert grade(by_topic(MANUAL)) > grade(by_length(MANUAL)) and "two years" in Search(by_topic(MANUAL)).best("guarantee") and words("A b-2") == ["a", "b", "2"]
