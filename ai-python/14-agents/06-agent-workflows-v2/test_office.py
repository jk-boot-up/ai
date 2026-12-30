"""Tests of the office. They use the recorded answers."""

import pytest
from office import LETTERS, Bank, Office, PowerCut, read


@pytest.fixture
def office(tmp_path):
    o = Office(tmp_path / "o.db", Bank())
    yield o
    o.db.close()


def test_the_model_reads_the_letters():
    got = {n: read({"letter": t}) for n, t in LETTERS.items()}
    assert [g["euros"] for g in got.values()] == [48, 310, 25, 62, 540] and [n for n, g in got.items() if g["receipt"] == "missing"] == ["case C"]


def test_small_amounts_are_paid_at_once(office):
    office.start("case D")
    assert office.bank.paid == {"case D": 62} and office.state("case D")[1] == "finished"


def test_large_amounts_wait(office):
    office.start("case B")
    assert office.state("case B")[1] == "a person decides" and not office.bank.paid
    office.decide("case B", True, "Ann")
    assert office.bank.paid == {"case B": 310}


def test_refused_means_not_paid(office):
    office.start("case E")
    office.decide("case E", False, "Ann")
    assert not office.bank.paid and office.state("case E")[0]["log"][-1] == "refused by Ann"


def test_a_power_cut_does_no_harm(tmp_path):
    bank = Bank()
    bank.cut = True
    o = Office(tmp_path / "p.db", bank)
    with pytest.raises(PowerCut):
        o.start("case A")
    o.db.close()
    o = Office(tmp_path / "p.db", bank)
    o.go_on("case A")
    o.db.close()
    assert bank.orders == 2 and bank.paid == {"case A": 48}
