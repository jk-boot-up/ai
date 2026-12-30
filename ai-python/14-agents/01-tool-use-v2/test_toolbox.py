"""Tests of the toolbox. They use the recorded answers."""

from toolbox import BAD, GOOD, calculate, card, date_after, run, score, talk_to, weekday


def test_tools():
    assert calculate(7, "/", 2) == 3.5 and weekday("1969-07-20") == "Sunday" and date_after("2027-12-31", 1) == "2028-01-01"


def test_card():
    f = card(date_after)["function"]
    assert f["name"] == "date_after" and f["parameters"]["properties"] == {"day": {"type": "string"}, "days": {"type": "integer"}} == f["parameters"]["properties"]


def test_mistakes_are_explained():
    assert "only calculate" in run(GOOD, "cook", {}) and run(GOOD, "weekday", {}) == "missing: day" and "does not work" in run(GOOD, "calculate", {"first": 1, "sign": "/", "second": 0})


def test_result_reaches_the_answer():
    said, used = talk_to("What is 387 times 46?")
    assert used[0][2] in ("17802", "17802.0") and "17802" in said.replace(",", "")


def test_good_cards_are_better():
    assert score(GOOD)[0] >= 9 and score(GOOD) >= score(BAD)
