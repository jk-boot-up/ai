"""Tests of the mechanic."""

import mechanic
from mechanic import PROGRAMS, changes, repair, run


def test_running():
    assert run("def f(x):\n    return x * 2\n", "f(4)") == 8


def test_endless_programs_are_stopped():
    assert "never ends" in mechanic.test("def f():\n    while True:\n        pass\n", [("f()", 1)])[0]


def test_failures_are_described():
    assert mechanic.test("def f():\n    return 1\n", [("f()", 2)]) == ["f() gives 1, but should give 2"]


def test_changes_are_small_and_different():
    code = "def f(a):\n    return a + 1\n"
    got = [c for c, _ in changes(code)]
    assert len(got) == len(set(got)) == 5 and "def f(a):\n    return a - 1\n" in got and code not in got


def test_repairs():
    for name in ("largest", "average", "shipping", "countdown"):
        code, tests = PROGRAMS[name]
        new, log, _ = repair(code, tests)
        assert new and not mechanic.test(new, tests) and 1 <= len(log) <= 2


def test_what_is_missing_cannot_be_found():
    assert repair(*PROGRAMS["initials"])[0] is None
