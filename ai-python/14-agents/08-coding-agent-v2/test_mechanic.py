"""Tests of the mechanic. They use the recorded answers."""

import mechanic
from mechanic import PROGRAMS, cut_out, healed, repair


def test_all_patients_are_ill():
    assert all(mechanic.test(c, t) for c, t in PROGRAMS.values())


def test_the_room():
    assert mechanic.test("def f(): return 2", ["f() == 2"]) == [] and "failed, it gave 2" in mechanic.test("def f(): return 2", ["f() == 3"])[0]
    assert "ZeroDivisionError" in mechanic.test("def f(): return 1 / 0", ["f() == 1"])[0] and "SyntaxError" in mechanic.test("def f(", ["1 == 1"])[0]


def test_cut_out():
    assert cut_out("Of course!\n```python\nx = 1\n```\nDone.") == "x = 1\n" and cut_out("x = 1") == "x = 1\n"


def test_what_is_called_repaired_passes_the_tests():
    for n in PROGRAMS:
        ok, log = repair(n)
        assert ok == (not mechanic.test(log[-1][0], PROGRAMS[n][1]))


def test_more_attempts_do_not_hurt():
    assert healed(1) <= healed(4) and healed(4) >= 4
