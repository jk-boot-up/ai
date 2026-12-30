"""Tests of the finished scissors. They use the recorded places."""

from scissors import MANUAL, PROGRAM, QUESTIONS, blind, by_headings, complete, gentle, grade, programs


def test_nothing_gets_lost():
    assert "".join(blind(MANUAL)) == MANUAL and "".join("".join(gentle(MANUAL)).split()) == "".join(MANUAL.split())


def test_pieces_are_not_too_long():
    assert max(map(len, gentle(MANUAL))) <= 160 and max(map(len, programs(PROGRAM))) <= 160


def test_the_path_of_headings_goes_along():
    assert any(p.startswith("Cleaning, Limescale: The orange lamp") for p in by_headings(MANUAL)) and len(by_headings(MANUAL)) == 7


def test_the_table_stays_whole():
    assert any("what to do" in p and "yellow" in p for p in by_headings(MANUAL)) and not any("what to do" in p and "yellow" in p for p in gentle(MANUAL))


def test_a_function_stays_whole():
    assert any(p.startswith("def price") and p.rstrip().endswith("cups * each") for p in programs(PROGRAM))


def test_headings_win():
    assert grade(by_headings(MANUAL)) > grade(gentle(MANUAL)) and all(complete(MANUAL.replace("#", ""), n) for _, n in QUESTIONS)
