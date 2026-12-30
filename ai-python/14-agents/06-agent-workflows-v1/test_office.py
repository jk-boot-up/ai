"""Tests of the office."""

import pytest
from office import LETTERS, Bank, PowerCut, Process, read


@pytest.fixture
def desk(tmp_path):
    p = Process(tmp_path / "o.json", Bank())
    for i, letter in enumerate(LETTERS):
        p.new(str(i), letter)
    return p


def test_reading():
    assert read(LETTERS[2]) == {"for": "Taxi", "euros": 25, "receipt": False}


def test_the_rules_decide(desk):
    desk.go()
    assert list(desk.where().values()) == ["done", "wait for a person", "ask back", "done", "wait for a person"] and desk.bank.paid == {"0": 48, "3": 62}


@pytest.mark.parametrize("when", ["read", "check", "pay"])
def test_a_power_cut_at_any_step_changes_nothing(desk, when):
    left = [1]
    with pytest.raises(PowerCut):
        desk.go(lambda at: at == when and bool(left) and bool(left.pop()))
    again = Process(desk.file, desk.bank)
    again.go()
    assert again.bank.paid == {"0": 48, "3": 62} and again.where()["1"] == "wait for a person"


def test_nobody_gets_past_the_person(desk):
    desk.go()
    desk.go()
    assert "1" not in desk.bank.paid
    desk.decide("1", True, "Maria")
    desk.go()
    assert desk.bank.paid["1"] == 310 and desk.cases["1"]["log"][-2:] == ["approved by Maria", "pay"]


def test_only_waiting_cases_can_be_decided(desk):
    desk.go()
    desk.decide("4", False, "Maria")
    desk.go()
    assert "4" not in desk.bank.paid
    for name in ("0", "4"):
        with pytest.raises(ValueError):
            desk.decide(name, True, "Maria")


def test_the_same_letter_twice(desk):
    desk.go()
    desk.new("0", LETTERS[0])
    desk.go()
    assert desk.bank.orders == 2
