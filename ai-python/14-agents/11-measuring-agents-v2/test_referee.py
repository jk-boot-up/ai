"""Tests of the referee. They use the recorded answers."""

import copy

from referee import BOOKS, LONG, TASKS, claims_a_change, summary, table, use, verdict, work


def test_tools():
    b = copy.deepcopy(BOOKS)
    assert "wool blanket" in use(b, "search", "102") and use(b, "search", "leo").count("order") == 2 and "nothing" in use(b, "search", "")
    assert use(b, "cancel", "104") == "done" and b["104"]["state"] == "cancelled" and use(b, "send_to", "order 101, Oslo") == "done" and b["101"]["to"] == "Oslo"
    assert "not possible" in use(b, "cancel", "102") and "search first" in use(b, "cancel", "9")


def test_verdict():
    b, want = copy.deepcopy(BOOKS), {"104": {"state": "cancelled"}}
    assert verdict(b, want) == "not done" and verdict(b, {}) == "right"
    b["104"]["state"] = "cancelled"
    assert verdict(b, want) == "right" and verdict(b, {}) == "harm"
    b["101"]["to"] = "Rome"
    assert verdict(b, want) == "harm"


def test_each_task_gets_its_own_books():
    work(TASKS[0][0], LONG, 8)
    assert BOOKS["104"]["state"] == "new"


def test_summary():
    s = summary(table())
    assert len(s) == 4 and s["right"].max() >= 5 and (s["right"] + s["harm"] <= len(TASKS)).all()


def test_claims():
    assert claims_a_change("Order 104 has been cancelled.") and not claims_a_change("It could not be cancelled.")
