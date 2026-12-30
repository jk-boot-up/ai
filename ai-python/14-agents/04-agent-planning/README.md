# Agent Planning

**The model plans a wonderful day. Unfortunately, the train is long gone by then. A planner that calculates helps, even when the market is suddenly closed.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![everything fits, and the train waits](docs/images/a-planner-that-calculates.svg)

Planning means thinking several steps ahead, and keeping to limits: opening hours, money, distances, and the departure of the train. Language models describe such plans beautifully, but they often do not add up.

Here, everybody does what they do best. A small real model understands the wish in ordinary words. A planner tries out the possibilities, and keeps to every limit. And when something goes wrong on the way, a new plan is made from where you are.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **planning** | deciding on several steps before the first one is taken |
| **constraint** | a limit that has to be kept to |
| **goal** | what is to be achieved in the end |
| **replanning** | making a new plan from where you are now |
| **solver** | a program that searches for the best plan |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the planner, with n sights | O(1), if nothing fits | far less than all orders, because of the limits | O(n! · n) |
| Time to check a plan with k sights | O(k) | O(k) | O(k) |
| Space | O(n) | O(n) | O(n) |

The wish is understood by a small open model on a laptop, and what it says is kept in the file answers.json. Large models plan better, but their plans should be checked as well. With more than about ten sights, this planner is too slow. Then a special library helps.

## The code

From [trip.py](trip.py):

```python
def understand(wish: str) -> dict:
    """The model turns ordinary language into numbers and lists. It does not plan anything."""
    return json.loads(
        text(wish, "Fill in the form for a day in a town. Give the times as hours from 0 to 24, so 4 in the afternoon is 16.", 120, FORM)
    )
```

```python
def let_the_model_plan(want: dict) -> list[str]:
    """For comparison: the model makes the whole plan by itself."""
    table = "\n".join(f"{n}: place {p}, takes {h:g} hours, costs {e} euros, open from {o[0]} to {o[1]}, {k}" for n, (p, h, e, o, k) in SIGHTS.items())
    form = {"type": "object", "properties": {"plan": {"type": "array", "items": {"enum": list(SIGHTS)}}}, "required": ["plan"]}
    task = f"{table}\nWalking from one place number to the next takes a quarter of an hour.\n\nPlan a day: {json.dumps(want)}\nWhich sights, in which order?"
    return json.loads(text(task, "", 120, form))["plan"]
```

```python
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
```

```python
def worth(plan: tuple[str, ...], want: dict) -> float:
    """What they like counts three, everything else one."""
    return sum(3 if SIGHTS[n][4] in want["likes"] else 1 for n in plan)
```

```python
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
```

```python
def clock(t: float) -> str:
    return f"{int(t)}:{round(t % 1 * 60):02d}"
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [trip.py](trip.py) | Planning a trip, and changing the plan: a real model understands the wish, and a planner makes a plan that keeps to every limit. |
| [demo.py](demo.py) | Follows a family through a day in a strange town, until it begins to rain. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_trip.py](test_trip.py) | Tests of the planner. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing a plan because it reads well | Go through it with a watch and a purse. A program does that in no time. |
| Sticking to the plan when the world has changed | Make a new one from where you are, with what is left of time and money |
| Not saying that something is impossible | If no plan fits, that is an important answer |

## When to use it, and when not

- **Yes:** Whenever several limits have to be kept to at the same time: trips, shifts, deliveries
- **No:** If you do not know yet what will come. Then plan only the next step.

## Try it yourself

1. Which sights does the planner leave out, although the family likes being outdoors?

   <details><summary>Answer</summary>

   The park. With it, there would not be enough time for the market and the tower as well.

   </details>

2. Why does the new plan begin at a quarter past ten, and not at nine?

   <details><summary>Answer</summary>

   The harbour has already been visited, and the time is gone.

   </details>

3. What does the planner do if only one hour is left?

   <details><summary>Answer</summary>

   It says that there is no such plan.

   </details>

## Sources

- Russell and Norvig, *Artificial Intelligence: A Modern Approach*, on planning; Valmeekam and others, *On the Planning Abilities of Large Language Models*, 2023; Kambhampati and others, *LLMs Can't Plan, But Can Help Planning*, 2024.

---

Agents. [All projects](../../index.md)
