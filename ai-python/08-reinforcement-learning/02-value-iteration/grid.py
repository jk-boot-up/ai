"""A robot on a small grid with a hole: how much is each square worth, and which way is best?"""

import random

MAP = ["....", ".##.", "...O", "S..G"]              # S start, G goal, O hole, # wall
WAYS = {"up": (-1, 0), "right": (0, 1), "down": (1, 0), "left": (0, -1)}
ARROW = {"up": "^", "right": ">", "down": "v", "left": "<"}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
Square = tuple[int, int]


class Grid:
    """The world of the robot. `slip` is the chance that it slides to the side, half of it to each."""

    def __init__(self, plan: list[str] = MAP, slip: float = 0.2, cost: float = 0.02) -> None:
        self.plan, self.slip, self.cost = plan, slip, cost
        self.squares = [(r, c) for r, row in enumerate(plan) for c, x in enumerate(row) if x != "#"]
        self.end = {s: {"G": 1.0, "O": -1.0}[plan[s[0]][s[1]]] for s in self.squares if plan[s[0]][s[1]] in "GO"}
        self.start = next(s for s in self.squares if plan[s[0]][s[1]] == "S")

    def move(self, s: Square, way: str) -> Square:
        """Walls and the edge stop the robot."""
        to = (s[0] + WAYS[way][0], s[1] + WAYS[way][1])
        return to if to in self.squares else s

    def outcomes(self, s: Square, way: str) -> list[tuple[float, Square]]:
        """Where it may end up, and how likely that is."""
        a, b = SIDES[way]
        return [(1 - self.slip, self.move(s, way)), (self.slip / 2, self.move(s, a)), (self.slip / 2, self.move(s, b))]


def worth(g: Grid, v: dict[Square, float], s: Square, way: str, patience: float) -> float:
    """What a step is worth: its cost, and the average worth of where it leads."""
    return -g.cost + patience * sum(p * v[to] for p, to in g.outcomes(s, way))


def value_iteration(g: Grid, patience: float = 0.95, exact: float = 1e-6) -> tuple[dict[Square, float], int, list[dict[Square, float]]]:
    """Each square asks its neighbours what they are worth, again and again, until nothing changes. O(rounds · squares · ways)."""
    v = {s: g.end.get(s, 0.0) for s in g.squares}
    history = [v]
    while True:
        new = {s: g.end[s] if s in g.end else max(worth(g, v, s, w, patience) for w in WAYS) for s in g.squares}
        change = max(abs(new[s] - v[s]) for s in g.squares)
        v = new
        history.append(v)
        if change < exact:
            return v, len(history) - 1, history


def best_ways(g: Grid, v: dict[Square, float], patience: float = 0.95) -> dict[Square, str]:
    return {s: max(WAYS, key=lambda w: worth(g, v, s, w, patience)) for s in g.squares if s not in g.end}


def policy_iteration(g: Grid, patience: float = 0.95) -> tuple[dict[Square, str], int]:
    """The other way: take any plan, find out what it is worth, improve it, and stop when it stays the same."""
    plan, rounds = dict.fromkeys((s for s in g.squares if s not in g.end), "up"), 0
    while True:
        rounds += 1
        v = {s: g.end.get(s, 0.0) for s in g.squares}
        for _ in range(500):
            v = {s: g.end[s] if s in g.end else worth(g, v, s, plan[s], patience) for s in g.squares}
        better = {s: max(WAYS, key=lambda w: (round(worth(g, v, s, w, patience), 9), w == plan[s])) for s in plan}
        if better == plan:
            return plan, rounds
        plan = better


def walk(g: Grid, plan: dict[Square, str], r: random.Random, longest: int = 100) -> tuple[bool, int]:
    """Follows a plan in the slippery world. Returns whether it reached the goal, and after how many steps."""
    s = g.start
    for i in range(longest):
        if s in g.end:
            return g.end[s] > 0, i
        s = r.choices([to for _, to in g.outcomes(s, plan[s])], [p for p, _ in g.outcomes(s, plan[s])])[0]
    return False, longest


def drawing(g: Grid, plan: dict[Square, str]) -> list[str]:
    return ["".join(x if x in "#OG" else ARROW[plan[r, c]] for c, x in enumerate(row)) for r, row in enumerate(g.plan)]
