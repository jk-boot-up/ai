"""Tests of the invoices. They use the recorded answers."""

import json

import pytest
from invoice import INVOICES, both_readings, faults, in_a_form, plain, right, with_a_check

GOOD = {"company": "Miller Ltd", "date": "2026-05-05", "items": [{"name": "chairs", "pieces": 3, "price": 40}], "total": 120}


def test_good_data_pass():
    assert faults(json.dumps(GOOD)) == [] and right(json.dumps(GOOD), INVOICES[0][1])


@pytest.mark.parametrize("change, why", [({"date": "5 May"}, "date"), ({"total": 40}, "add up"), ({"items": [{"name": "x"}]}, "incomplete")])
def test_faults_are_found(change, why):
    assert why in faults(json.dumps(GOOD | change))[0]


def test_not_even_data():
    assert faults("Here you are: {}") == ["this is not pure JSON"] and faults("{}") == ["something is missing"] and faults("[]") == ["something is missing"]


def test_the_form_always_gives_data():
    assert all("this is not pure JSON" not in faults(in_a_form(t)) for t, _ in INVOICES)


def test_each_step_helps():
    a = sum(not faults(plain(t)) for t, _ in INVOICES)
    b, c = (sum(right(x, w) for x, w in ((f(t), w) for t, w in INVOICES)) for f in (in_a_form, lambda t: with_a_check(t)[0]))
    assert a <= b <= c


def test_the_program_finds_the_right_reading():
    line = GOOD | {"items": [{"name": "chairs", "pieces": 3, "price": 120}]}
    assert json.loads(both_readings(json.dumps(line)))["items"][0]["price"] == 40 and json.loads(both_readings(json.dumps(GOOD))) == GOOD


def test_a_wrong_invoice_is_not_repaired():
    assert faults(both_readings(json.dumps(GOOD | {"total": 150})))


def test_a_misread_date_passes_every_check():
    wrong = [w[0] for t, w in INVOICES if not right(both_readings(in_a_form(t)), w)]
    assert wrong == ["Quick Print"] and not faults(both_readings(in_a_form(INVOICES[8][0])))
