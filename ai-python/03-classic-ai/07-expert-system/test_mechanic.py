"""Tests of the questions, the conclusions and how sure they are."""

import pytest
from mechanic import QUESTIONS, RULES, Mechanic, Rule, together


def mechanic(*signs, rules=None):
    asked = []

    def ask(question):
        asked.append(question)
        return question in [QUESTIONS[s] for s in signs]

    return Mechanic(ask, rules or list(RULES)), asked


@pytest.mark.parametrize(("signs", "cause"), [
    (["the lamps are dark"], "the battery is flat"), (["the engine turns", "the tank is empty"], "there is no fuel"),
    (["the engine turns", "it smells of fuel"], "the spark plugs are wet"), (["it only clicks"], "the starter is broken")])
def test_the_first_cause(signs, cause):
    assert mechanic(*signs)[0].diagnose()[0][0] == cause


def test_no_question_is_asked_twice():
    m, asked = mechanic("the lamps are dark", "it only clicks", "it is very cold")
    m.diagnose()
    assert len(asked) == len(set(asked))


def test_nothing_is_known():
    assert mechanic()[0].diagnose() == []


def test_reasons_add_up_but_never_beyond_certain():
    assert together(0.8, 0.5) == pytest.approx(0.9)
    assert together(0.3, 0.6) == pytest.approx(together(0.6, 0.3))
    assert together(1, 0.5) == 1 and together(0, 0.4) == 0.4
    sure = mechanic("the lamps are dark", "it only clicks", "it is very cold")[0].diagnose()[0][1]
    assert sure == pytest.approx(0.96)


def test_a_rule_can_be_added():
    extra = Rule(("it smells of fuel",), "the hose leaks", 0.9)
    assert mechanic("it smells of fuel", rules=[*RULES, extra])[0].diagnose()[0][0] == "the hose leaks"
