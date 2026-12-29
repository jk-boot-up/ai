"""Tests: A* finds ways as short as Dijkstra's method, and looks at fewer towns."""

import math
import random

from drive import both_ways, shortest, straight


def random_map(rng, n=25):
    places = {str(i): (rng.uniform(0, 100), rng.uniform(0, 100)) for i in range(n)}
    pairs = [(a, b) for a in places for b in places if a < b and rng.random() < 0.15]
    return places, both_ways([(a, b, math.dist(places[a], places[b]) * rng.uniform(1, 1.5)) for a, b in pairs])


def test_as_short_as_without_a_guess():
    rng = random.Random(1)
    looked = [0, 0]
    for _ in range(60):
        places, roads = random_map(rng)
        plain, clever = shortest(roads, "0", "1"), shortest(roads, "0", "1", straight(places, "1"))
        assert math.isclose(plain.length, clever.length) or plain.length == clever.length == math.inf
        looked[0] += len(plain.looked_at)
        looked[1] += len(clever.looked_at)
        if clever.towns:
            assert math.isclose(clever.length, sum(roads[a][b] for a, b in zip(clever.towns, clever.towns[1:], strict=False)))
    assert looked[1] < looked[0] * 0.8


def test_the_way_with_fewer_roads_is_not_always_shorter():
    roads = both_ways([("a", "b", 10), ("a", "c", 3), ("c", "b", 3)])
    assert shortest(roads, "a", "b").towns == ["a", "c", "b"]


def test_start_is_goal_and_no_road():
    roads = both_ways([("a", "b", 1), ("c", "d", 1)])
    assert shortest(roads, "a", "a").length == 0
    assert shortest(roads, "a", "d").towns == []


def test_a_guess_that_is_too_high_can_miss_the_best_way():
    roads = both_ways([("a", "b", 1), ("b", "d", 1), ("a", "c", 2), ("c", "d", 2)])
    assert shortest(roads, "a", "d", lambda t: 10 if t == "b" else 0).length == 4 > shortest(roads, "a", "d").length
