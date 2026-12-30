"""Tests of the shop. They use the recorded answers."""

from clerk import TASKS, calculate, details, exam, find, only_talks, right, work


def test_tools():
    assert find("lamps") == "A10 floor lamp, A11 desk lamp, A12 bedside lamp" and details("D40") == "wool blanket: 35 euros, 6 in stock" and calculate("3 * 49") == "147"


def test_tools_say_what_is_wrong():
    assert "Use find first" in details("lamp") and "write it like" in calculate("open('x')") and "write it like" in calculate("9**9") and "try a single word" in find("moon")


def test_right():
    assert right("It costs 147 euros.", ["147"]) and not right("It costs 1470 euros.", ["147"])


def test_more_rounds_solve_more():
    assert exam(3)[0] < exam(12)[0]


def test_talking_is_not_acting():
    assert sum(only_talks(t) is not None for t, _ in TASKS) >= 4


def test_a_simple_task():
    answer, log = work(TASKS[0][0])
    assert "35" in answer and log[-1][3].startswith("wool blanket")
