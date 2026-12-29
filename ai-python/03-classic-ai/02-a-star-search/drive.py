"""The shortest drive between two towns: Dijkstra's method, and A* with a guess of the rest of the way."""

import heapq
import math
from collections.abc import Callable
from dataclasses import dataclass

Roads = dict[str, dict[str, float]]
Map = dict[str, tuple[float, float]]


@dataclass(frozen=True)
class Drive:
    towns: list[str]
    length: float
    looked_at: list[str]


def both_ways(roads: list[tuple[str, str, float]]) -> Roads:
    out: Roads = {}
    for a, b, length in roads:
        out.setdefault(a, {})[b] = length
        out.setdefault(b, {})[a] = length
    return out


def straight(places: Map, goal: str) -> Callable[[str], float]:
    """The guess: as the crow flies. No road is ever shorter, so the guess is never too high."""
    return lambda town: math.dist(places[town], places[goal])


def shortest(roads: Roads, start: str, goal: str, guess: Callable[[str], float] = lambda town: 0.0) -> Drive:
    """Always goes on from the town with the smallest "driven so far + guess of the rest". O(roads * log towns).

    With a guess of 0 this is Dijkstra's method. With a guess that is never too high, it is A*, and the way is still the shortest.
    """
    driven, came_from, looked_at = {start: 0.0}, {start: None}, []
    waiting = [(guess(start), start)]
    while waiting:
        _, town = heapq.heappop(waiting)
        if town in looked_at:
            continue                       # an old, longer entry
        looked_at.append(town)
        if town == goal:
            break
        for following, length in roads.get(town, {}).items():
            total = driven[town] + length
            if total < driven.get(following, math.inf):
                driven[following], came_from[following] = total, town
                if following in looked_at:
                    looked_at.remove(following)
                heapq.heappush(waiting, (total + guess(following), following))
    if goal not in came_from:
        return Drive([], math.inf, looked_at)
    towns, town = [], goal
    while town is not None:
        towns.append(town)
        town = came_from[town]
    return Drive(towns[::-1], driven[goal], looked_at)
