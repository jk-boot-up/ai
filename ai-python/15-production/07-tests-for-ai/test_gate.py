"""Tests of the gate. They use the recorded answers."""

from gate import CASES, VERSIONS, Report, exam, gate, moved


def test_the_gate_with_made_up_reports():
    cases = [("a", ("", ""), True), ("b", ("", ""), False), ("c", ("", ""), False)]
    old = Report([True, True, False], 0)
    assert gate(old, Report([True, True, True], 0), cases) == (True, [])
    assert gate(old, Report([False, True, True], 0), cases)[1] == ["must never go wrong: a"]
    assert "only 1 right" in gate(old, Report([True, False, False], 0), cases)[1][0]


def test_moved():
    cases = [("a", ("", ""), True), ("b", ("", ""), False)]
    assert moved(Report([True, False], 0), Report([False, True], 0), cases) == (["b"], ["a"])


def test_the_same_version_passes_or_only_fails_in_the_untouchable_cases():
    r = exam("old")
    assert all(w.startswith("must") for w in gate(r, r)[1]) and len(r.right) == len(CASES)


def test_only_the_version_with_examples_gets_in():
    r = {v: exam(v) for v in VERSIONS}
    assert [v for v in ("short", "careful", "examples") if gate(r["old"], r[v])[0]] == ["examples"]
