"""Tests of the help desk. They use the recorded answers."""

import pytest
from desk import EXAM, SORRY, Desk, exam, service, words
from fastapi.testclient import TestClient


@pytest.fixture(scope="module")
def desk():
    return Desk()


def test_the_right_piece_is_found(desk):
    assert "E47" in desk.find("What does E47 mean?")[0][1] and words("The two Holidays") == ["two", "holiday"]


def test_every_answer_has_a_proof_that_exists(desk):
    for q, _, _ in EXAM:
        a = desk.answer(q)
        assert (a["source"] is None) == (a["answer"] == SORRY)
        assert a["proof"] is None or any(a["proof"].strip().rstrip(".").lower() in p.lower() for _, p in desk.pieces)


def test_the_exam(desk):
    r = exam(desk)
    assert r["found"] >= 7 and r["right"] >= 6 and r["quiet"] >= 2


def test_the_service_and_its_memory():
    d = Desk()
    c = TestClient(service(d))
    a, b = (c.post("/ask", json={"text": t}).json() for t in ("How many days of holiday do I get?", "how many days of holiday do i get"))
    assert "28" in a["answer"] and b["remembered"] and d.calls == 1 and c.get("/health").json()["answered"] == 1 and c.post("/ask", json={"text": ""}).status_code == 422
