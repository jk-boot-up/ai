"""Planning a trip, and changing the plan: a real model understands the wish, and a planner makes a plan that keeps to every limit."""

import json
from itertools import combinations, permutations

from model import text

SIGHTS = {  # where it is on a line through the town, hours, euros, open from and to, and what it is
    "castle": (0, 2.0, 12, (9, 17), "history"),
    "harbour": (3, 1.0, 0, (0, 24), "outdoors"),
    "art museum": (1, 2.0, 15, (10, 18), "art"),
    "market": (2, 1.0, 5, (8, 13), "food"),
    "tower": (2, 1.0, 9, (10, 22), "view"),
    "park": (4, 1.5, 0, (0, 24), "outdoors"),
    "aquarium": (3, 2.0, 20, (9, 18), "animals"),
    "old church": (1, 0.5, 0, (9, 19), "history"),
}
KINDS = sorted({s[4] for s in SIGHTS.values()})
WALK = 0.25  # hours from one point on the line to the next
FORM = {
    "type": "object",
    "properties": {
        "start": {"type": "integer"},
        "end": {"type": "integer"},
        "euros": {"type": "integer"},
        "likes": {"type": "array", "items": {"enum": KINDS}},
        "must_see": {"type": "array", "items": {"enum": list(SIGHTS)}},
    },
    "required": ["start", "end", "euros", "likes", "must_see"],
}
WISH = "We arrive at 9 in the morning, and our train leaves at 4 in the afternoon. We have 40 euros for tickets. "
WISH += "We love being outdoors, and good food. And we really must see the castle!"


def understand(wish: str) -> dict:
    """The model turns ordinary language into numbers and lists. It does not plan anything."""
    return json.loads(
        text(wish, "Fill in the form for a day in a town. Give the times as hours from 0 to 24, so 4 in the afternoon is 16.", 120, FORM)
    )


def let_the_model_plan(want: dict) -> list[str]:
    """For comparison: the model makes the whole plan by itself."""
    table = "\n".join(f"{n}: place {p}, takes {h:g} hours, costs {e} euros, open from {o[0]} to {o[1]}, {k}" for n, (p, h, e, o, k) in SIGHTS.items())
    form = {"type": "object", "properties": {"plan": {"type": "array", "items": {"enum": list(SIGHTS)}}}, "required": ["plan"]}
    task = f"{table}\nWalking from one place number to the next takes a quarter of an hour.\n\nPlan a day: {json.dumps(want)}\nWhich sights, in which order?"
    return json.loads(text(task, "", 120, form))["plan"]


def walk_through(
    plan: list[str], want: dict, closed: tuple[str, ...] = (), now: float | None = None, here: int = 2
) -> tuple[list[tuple[str, float, float]], list[str]]:
    """Goes through the plan with a watch and a purse. Returns the timetable, and everything that is wrong with it."""
    t, money, table, wrong = want["start"] if now is None else now, want["euros"], [], []
    for name in plan:
        p, hours, euros, (first, last), _ = SIGHTS[name]
        t = max(t + abs(p - here) * WALK, first)
        table.append((name, t, t + hours))
        t, money, here = t + hours, money - euros, p
        if name in closed:
            wrong.append(f"{name} is closed today")
        if t > last:
            wrong.append(f"{name} closes at {last}")
    if t > want["end"]:
        wrong.append(f"back at {clock(t)}, but the train leaves at {want['end']}")
    if money < 0:
        wrong.append(f"{-money} euros too much")
    if len(set(plan)) < len(plan):
        wrong.append("something twice")
    return table, wrong + [f"{m} is missing" for m in want["must_see"] if m not in plan]


def worth(plan: tuple[str, ...], want: dict) -> float:
    """What they like counts three, everything else one."""
    return sum(3 if SIGHTS[n][4] in want["likes"] else 1 for n in plan)


def planner(want: dict, closed: tuple[str, ...] = (), now: float | None = None, here: int = 2, done: tuple[str, ...] = ()) -> list[str]:
    """Tries out every choice and every order, and takes the best of those that keep to all the limits."""
    free = [n for n in SIGHTS if n not in closed and n not in done]
    left = want | {
        "must_see": [m for m in want["must_see"] if m not in done and m not in closed],
        "euros": want["euros"] - sum(SIGHTS[n][2] for n in done),
    }
    best, score = [], (-1.0, 0.0)
    for k in range(len(free) + 1):
        for some in combinations(free, k):
            if (
                any(m not in some for m in left["must_see"])
                or sum(SIGHTS[n][1] for n in some) > left["end"] - (left["start"] if now is None else now)
                or worth(some, left) < score[0]
            ):
                continue
            for order in permutations(some):
                table, wrong = walk_through(list(order), left, closed, now, here)
                end = table[-1][2] if table else 0
                if not wrong and (worth(some, left), -end) > score:
                    best, score = list(order), (worth(some, left), -end)
    return best


def clock(t: float) -> str:
    return f"{int(t)}:{round(t % 1 * 60):02d}"
