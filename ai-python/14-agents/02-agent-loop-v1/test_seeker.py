"""Tests of the seeker."""

from seeker import Forgetful, Seeker, World, fixed_plan, loop


def test_world_answers_honestly():
    w = World()
    assert w.act(("go", "bedroom")) == "that does not work" and w.room == "hall" and w.act(("go", "kitchen")) == "now in the kitchen" and w.act(("look", "sink")) == "nothing"


def test_the_loop_finds_the_key():
    found, log = loop(World())
    assert found and log[-1][2] == "the key"


def test_the_fixed_plan_runs_into_a_wall():
    assert fixed_plan(World())[0] is False


def test_nothing_is_done_twice():
    log = loop(World({"bedroom"}))[1]
    looks = [a for _, a, _ in log if a.startswith("look")]
    assert len(looks) == len(set(looks)) and [r for _, _, r in log].count("that does not work") == 1


def test_a_locked_door_ends_honestly():
    found, log = loop(World({"bedroom"}))
    assert not found and len(log) < 20 and sum(a.startswith('look') for _, a, _ in log) == 7


def test_a_limit_stops_the_forgetful():
    found, log = loop(World(), 12, Forgetful())
    assert not found and len(log) == 12 and len({a for _, a, _ in log}) == 1


def test_way():
    s = Seeker()
    s.map = {"hall": ["kitchen", "living room"], "living room": ["hall", "bedroom"]}
    assert s.way("hall", lambda r: r == "bedroom") == "living room" and s.way("hall", lambda r: r == "moon") is None
