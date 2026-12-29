"""Tests of wide and deep search on mazes with known answers and on random ones."""

import random

import pytest
from maze import find, neighbours, search


def right_way(maze, way):
    return all(b in neighbours(maze, a) for a, b in zip(way, way[1:], strict=False)) and way[0] == find(maze, "S") and way[-1] == find(maze, "G")


def test_a_corridor():
    assert search(["S..G"]).way == [(0, 0), (0, 1), (0, 2), (0, 3)]


def test_no_way():
    assert search(["S#G"]).way == [] == search(["S#G"], wide=False).way


def test_a_goal_is_needed():
    with pytest.raises(ValueError):
        search(["S.."])


def distance(maze):
    """The shortest distance by simple repetition, slow but certain."""
    far = {find(maze, "S"): 0}
    for _ in range(len(maze) * len(maze[0])):
        for place in list(far):
            for n in neighbours(maze, place):
                far[n] = min(far.get(n, 10**9), far[place] + 1)
    return far.get(find(maze, "G"))


def test_random_mazes():
    rng = random.Random(4)
    for _ in range(60):
        cells = [["#" if rng.random() < 0.3 else "." for _ in range(7)] for _ in range(6)]
        cells[0][0], cells[5][6] = "S", "G"
        maze = ["".join(row) for row in cells]
        best = distance(maze)
        for wide in (True, False):
            result = search(maze, wide)
            assert len(set(result.looked_at)) == len(result.looked_at)
            assert bool(result.way) == (best is not None)
            if result.way:
                assert right_way(maze, result.way)
                assert len(result.way) - 1 == best if wide else len(result.way) - 1 >= best
