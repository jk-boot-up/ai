"""Tests of the service. It really runs, on this computer only."""

import json

import pytest
from service import Flat, Service, train
from visitor import Running, complaint

GOOD = {"size": 60, "floor": 2, "street": "quiet"}


@pytest.fixture(scope="module")
def shop(tmp_path_factory):
    f = tmp_path_factory.mktemp("m") / "model.json"
    f.write_text(json.dumps(train("first")))
    with Running(f) as r:
        r.file = f
        yield r


def test_answers(shop):
    state, a = shop.ask("/rent", GOOD)
    assert state == 200 and a["model"] == "first" and 600 < a["euros"] < 800


def test_wrong_questions_are_refused(shop):
    for wrong in ({}, GOOD | {"street": "golden"}, GOOD | {"floor": -1}, GOOD | {"size": None}):
        state, a = shop.ask("/rent", wrong)
        assert state == 422 and complaint(a)


def test_unknown_address(shop):
    assert shop.ask("/secret")[0] == 404


def test_exchange_and_refusal(shop):
    shop.file.write_text(json.dumps(train("second")))
    assert shop.ask("/reload", {}) == (200, {"model": "second"})
    shop.file.write_text(json.dumps({"name": "bad", "weights": [-9999, 0, 0, 0]}))
    assert shop.ask("/reload", {})[0] == 409 and shop.ask("/health")[1]["model"] == "second"


def test_better_with_more_columns(tmp_path):
    f = tmp_path / "m.json"
    f.write_text(json.dumps(train("x")))
    s = Service(f)
    s.load()
    assert s.rent(Flat(size=60, floor=5, street="quiet")) > s.rent(Flat(size=60, floor=5, street="busy"))
