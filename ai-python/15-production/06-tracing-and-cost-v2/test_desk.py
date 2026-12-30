"""Tests of the receipts. They use the recorded answers."""

import pytest
from desk import QUESTIONS, Desk, by_step, cents, questions, receipt, without_numbers


@pytest.fixture(scope="module")
def spans():
    d = Desk()
    for q in QUESTIONS:
        d.answer(q)
    return d.drawer.spans


def test_every_question_has_four_steps(spans):
    assert len(spans) == 4 * len(QUESTIONS)
    for _, _, s in questions(spans):
        assert sorted(x.name for x in receipt(spans, s.context.trace_id)) == ["check", "question", "search", "write"]


def test_steps_hang_below_their_question(spans):
    q = next(s for s in spans if s.name == "question")
    assert q.parent is None and all(s.parent.span_id == q.context.span_id for s in receipt(spans, q.context.trace_id) if s is not q)


def test_costs_add_up(spans):
    assert sum(map(cents, spans)) == pytest.approx(sum(c for c, _, _ in questions(spans))) == pytest.approx(sum(c for _, _, c in by_step(spans).values()))


def test_nothing_private(spans):
    assert without_numbers("Write to ann@example.org or 0170 5551234, room 12") == "Write to [hidden] or [hidden], room 12"
    assert not any("5551234" in str(v) for s in spans for v in s.attributes.values())
