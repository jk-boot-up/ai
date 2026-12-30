# Value Iteration

**Goal, hole and slippery ground. How much is each square worth? The good news spreads from neighbour to neighbour.**

![after one round, and after four](docs/images/the-good-news-spreads.svg)

A robot wants to reach its goal, and it may slip. The next step is not enough: it has to think about where that step will lead.

The answer is a number for each square: how good is it to stand here? Whoever knows these numbers only has to look at the neighbours. Here, the robot knows the rules of its world. Later, it will have to do without them.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **state** | where you are |
| **action** | what you can do |
| **value** | how much is still to come from here, on average |
| **policy** | the plan: what to do in each state |
| **discount** | patience: what comes later counts a little less |
| **Bellman equation** | a square is worth as much as the best step from it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, s squares, a actions | O(s · a) | O(s · a) | O(s² · a), if every step can lead anywhere |
| Rounds until it is exact | few with little patience | O(log(1 / exact) / (1 - patience)) | the same |
| Space | O(s) | O(s) | O(s) |

## The code

From [grid.py](grid.py):

```python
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
```

```python
def worth(g: Grid, v: dict[Square, float], s: Square, way: str, patience: float) -> float:
    """What a step is worth: its cost, and the average worth of where it leads."""
    return -g.cost + patience * sum(p * v[to] for p, to in g.outcomes(s, way))
```

```python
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
```

```python
def best_ways(g: Grid, v: dict[Square, float], patience: float = 0.95) -> dict[Square, str]:
    return {s: max(WAYS, key=lambda w: worth(g, v, s, w, patience)) for s in g.squares if s not in g.end}
```

```python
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
```

| File | What is in it |
| --- | --- |
| [grid.py](grid.py) | A robot on a small grid with a hole: how much is each square worth, and which way is best? |
| [demo.py](demo.py) | Follows a robot on slippery ground that wants to reach its goal and not fall into the hole. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_grid.py](test_grid.py) | Tests of the planner. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Patience of exactly 1 in a world without an end | Then the numbers can grow for ever |
| Forgetting the cost of a step | Then the robot does not mind walking in circles |
| Following the numbers and not the steps | The best neighbour is not enough on slippery ground. Count where you might slip. |

## When to use it, and when not

- **Yes:** Small worlds whose rules are known: stores, machines, simple games
- **No:** If nobody knows the rules, or if there are billions of states

## Try it yourself

1. The goal is worth 1, patience is 0.95, a step costs 0.02, nothing slips. How much is the square before the goal worth?

   <details><summary>Answer</summary>

   0.95 · 1 - 0.02 = 0.93.

   </details>

2. And the square before that one?

   <details><summary>Answer</summary>

   0.95 · 0.93 - 0.02 = 0.86.

   </details>

3. Why does the robot beside the hole go to the left, although the goal is below it?

   <details><summary>Answer</summary>

   If it went down, it could slip to the right, into the hole.

   </details>

## Sources

- Bellman, *Dynamic Programming*, 1957; Howard, 1960, for improving a plan.

---

Learning by trying. [All projects](../../index.md)
