"""Tests: every plan works, none is longer than needed, and hopeless goals are noticed."""

from itertools import product

from robot import Action, check, plan, suitcase_actions

START = frozenset({"suitcase closed", "shirt dirty", "book clean"})
GOAL = frozenset({"shirt packed", "book packed", "suitcase closed"})


def test_the_plan_works_and_is_the_shortest():
    actions = suitcase_actions(["shirt", "book"])
    steps, _ = plan(START, GOAL, actions)
    assert check(START, GOAL, steps) and len(steps) == 6
    assert not any(check(START, GOAL, list(shorter)) for n in range(5) for shorter in product(actions, repeat=n))


def test_nothing_to_do():
    assert plan(GOAL, GOAL, suitcase_actions([])) == ([], 1)


def test_a_hopeless_goal():
    assert plan(START, frozenset({"moon packed"}), suitcase_actions(["shirt", "book"]))[0] is None


def test_an_action_changes_the_world():
    action = Action("eat", frozenset({"cake"}), frozenset({"happy"}), frozenset({"cake"}))
    assert action.possible(frozenset({"cake"})) and not action.possible(frozenset())
    assert action.after(frozenset({"cake", "tea"})) == {"happy", "tea"}


def test_the_wrong_order_is_noticed():
    actions = suitcase_actions(["shirt", "book"])
    steps, _ = plan(START, GOAL, actions)
    assert not check(START, GOAL, steps[::-1])
