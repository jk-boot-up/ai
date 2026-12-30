"""Tests of the planner. They use the recorded answers."""

from trip import WISH, clock, let_the_model_plan, planner, understand, walk_through, worth

WANT = {"start": 9, "end": 16, "euros": 40, "likes": ["food", "outdoors"], "must_see": ["castle"]}


def test_the_wish_is_understood():
    got = understand(WISH)
    assert (got["start"], got["end"], got["euros"]) == (9, 16, 40) and got["must_see"] == ["castle"]


def test_walking_through_finds_mistakes():
    wrong = walk_through(["aquarium", "art museum", "market"], WANT)[1]
    assert "market closes at 13" in wrong and "castle is missing" in wrong and walk_through(["castle", "castle"], WANT)[1] == ["something twice"]


def test_the_planner_keeps_to_all_limits():
    plan = planner(WANT)
    assert walk_through(plan, WANT)[1] == [] and "castle" in plan and "market" in plan


def test_it_is_at_least_as_good_as_the_model():
    a, b = let_the_model_plan(WANT), planner(WANT)
    assert walk_through(a, WANT)[1] or worth(tuple(b), WANT) >= worth(tuple(a), WANT)


def test_closed_places_are_avoided():
    assert "market" not in planner(WANT, ("market",)) and planner(WANT | {"end": 10}) == []


def test_clock():
    assert clock(9.25) == "9:15" and clock(13) == "13:00"
