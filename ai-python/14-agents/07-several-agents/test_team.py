"""Tests of the team. They use the recorded answers."""

from team import JOBS, checker, coordinator, finished, order, writer


def test_order():
    assert order(JOBS[2]) == "a choir evening, on Friday at 7 o'clock, old church, it is free"


def test_checker():
    assert checker(JOBS[2], "Friday at 7 in the old church, free.") == "" and checker(JOBS[2], "Friday at 7, free!") == "the word old church has to be in it; no exclamation marks are allowed"
    assert "it has 40 words" in checker(JOBS[2], "Friday 7 old church free " + "la " * 35)


def test_the_coordinator_stops():
    log = coordinator(JOBS[0], 3)
    assert 1 <= len(log) <= 3 and all(c for _, c in log[:-1])


def test_working_together_helps():
    assert finished(5) > finished(1)


def test_drafts_are_in_one_line():
    assert "\n" not in writer(JOBS[1])
