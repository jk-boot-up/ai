"""Tests of the tools, and of the program that reads the lines. They use the recorded answers."""

from desk import QUESTIONS, alone, calculator, calendar, exam, find_call, with_tools


def test_calculator():
    assert calculator("3 * (4 + 5)") == "27" and calculator("-2.5 + 1") == "-1.5" and calculator("7/2") == "3.5"


def test_calculator_refuses_everything_else():
    assert all("does not work" in calculator(t) for t in ("__import__('os')", "2 ** 9999", "1 / 0", "3 +", "a + 1")) and calculator("1+" * 99) == "too long"


def test_calendar():
    assert calendar("1969-07-20") == "Sunday" and "does not work" in calendar("2027-02-30")


def test_finding_a_line():
    assert find_call("Let me see.\nCALCULATOR: 1 + 1") == ("CALCULATOR", "1 + 1") and find_call("I like my calculator: it is red.") is None


def test_tools_help():
    assert sum(exam(lambda q: with_tools(q)[0])) >= 8 > sum(exam(alone))


def test_the_tool_is_really_used():
    assert with_tools(QUESTIONS[0][0])[1][1] == "RESULT: 17802"
