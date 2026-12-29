"""A timetable with as few clashes as possible: climbing by small changes, and simulated annealing."""

import math
import random
from collections.abc import Callable
from itertools import combinations

Timetable = dict[str, int]                 # the hour of each course
Pupils = dict[str, list[str]]              # the courses that each pupil has chosen


def clashes(timetable: Timetable, pupils: Pupils) -> int:
    """How often a pupil would have to be in two rooms at the same hour."""
    return sum(timetable[a] == timetable[b] for courses in pupils.values() for a, b in combinations(courses, 2))


def climb(timetable: Timetable, pupils: Pupils, hours: int) -> tuple[Timetable, int]:
    """Takes the best single change again and again, until none helps any more. Returns the timetable and the number of changes."""
    now, changes = dict(timetable), 0
    while True:
        options = [{**now, course: hour} for course in now for hour in range(hours) if hour != now[course]]
        best = min(options, key=lambda t: clashes(t, pupils))
        if clashes(best, pupils) >= clashes(now, pupils):
            return now, changes
        now, changes = best, changes + 1


def again_and_again(new_start: Callable[[], Timetable], pupils: Pupils, hours: int, tries: int) -> tuple[Timetable, list[int]]:
    """Climbs from several random starts, and keeps the best end."""
    ends = [climb(new_start(), pupils, hours)[0] for _ in range(tries)]
    return min(ends, key=lambda t: clashes(t, pupils)), [clashes(t, pupils) for t in ends]


def anneal(timetable: Timetable, pupils: Pupils, hours: int, steps: int, rng: random.Random, hot: float = 3.0, cold: float = 0.05) -> Timetable:
    """Makes random changes. A worse one is allowed too, often while it is hot, and hardly ever when it is cold."""
    now = best = dict(timetable)
    cost = lowest = clashes(now, pupils)
    for i in range(steps):
        heat = hot * (cold / hot) ** (i / steps)
        course, hour = rng.choice(list(now)), rng.randrange(hours)
        then = {**now, course: hour}
        price = clashes(then, pupils)
        if price <= cost or rng.random() < math.exp((cost - price) / heat):
            now, cost = then, price
            if cost < lowest:
                best, lowest = now, cost
    return best


def random_start(courses: list[str], hours: int, rng: random.Random) -> Timetable:
    return {course: rng.randrange(hours) for course in courses}
