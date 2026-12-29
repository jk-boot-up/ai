# Planning

**A robot packs a suitcase. The shirt is dirty and the case is closed, so what has to happen first?**

![six steps, in an order that works](docs/images/the-plan.svg)

Planning means finding actions, and their order, that lead from the world as it is to the world as it should be. Each action is described by two things: what it needs, and what it changes.

The robot does not get a list of steps. It gets a goal, and finds the steps itself. The same idea lives on in today's AI agents, which plan with tools in place of a suitcase.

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
| **action** | something that the robot can do |
| **precondition** | what has to be true before an action is possible |
| **effect** | what the action makes true, and what is no longer true |
| **goal** | what shall be true at the end; everything else does not matter |
| **plan** | actions in an order that works |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, for n things that can be true | the goal already holds: O(1) | grows with the worlds that can be reached | O(2ⁿ) worlds |
| Space | O(1) | all worlds seen so far | O(2ⁿ) |
| Length of the plan | the shortest | the shortest | no plan: this is noticed for certain |

Two more dirty shirts make the search sixteen times larger. Real planners use a guess of the rest, as A* does, or solve independent parts one by one.

## The code

From [robot.py](robot.py):

```python
@dataclass(frozen=True)
class Action:
    """Possible when all of `needs` are true and none of `forbids`. Afterwards `adds` is true, and `removes` is not."""

    name: str
    needs: World
    adds: World
    removes: World = frozenset()
    forbids: World = frozenset()

    def possible(self, world: World) -> bool:
        return self.needs <= world and not self.forbids & world

    def after(self, world: World) -> World:
        return (world - self.removes) | self.adds
```

```python
def plan(start: World, goal: World, actions: list[Action]) -> tuple[list[Action] | None, int]:
    """A shortest list of actions from the start to a world where the whole goal is true, by wide search. Also returns the number of worlds looked at."""
    waiting, came_from, looked_at = deque([start]), {start: None}, 0
    while waiting:
        world = waiting.popleft()
        looked_at += 1
        if goal <= world:
            steps = []
            while came_from[world]:
                world, action = came_from[world]
                steps.append(action)
            return steps[::-1], looked_at
        for action in actions:
            if action.possible(world):
                then = action.after(world)
                if then not in came_from:
                    came_from[then] = (world, action)
                    waiting.append(then)
    return None, looked_at
```

```python
def check(start: World, goal: World, steps: list[Action]) -> bool:
    """Plays the plan step by step. True if every step is possible and the goal is reached."""
    world = start
    for action in steps:
        if not action.possible(world):
            return False
        world = action.after(world)
    return goal <= world
```

| File | What is in it |
| --- | --- |
| [robot.py](robot.py) | A robot that plans: actions with conditions and effects, and a search for the right order. |
| [demo.py](demo.py) | Follows a robot that has to pack a suitcase, and must first find out in which order. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_robot.py](test_robot.py) | Tests: every plan works, none is longer than needed, and hopeless goals are noticed. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting what an action destroys | After washing, the shirt is no longer dirty, but it is not clean either: it is wet |
| A goal that says too little | Without "suitcase closed" in the goal, the robot leaves it open |
| Trusting a plan without checking it | Play it step by step. `check` is six lines long. |

## When to use it, and when not

- **Yes:** Robots, logistics, games, and any task with clear actions
- **No:** A world that changes while you plan: plan a few steps, look again, and plan anew

## Try it yourself

1. The robot may also use a dryer that dries everything at once. How do you describe it?

   <details><summary>Answer</summary>

   One action that needs a wet shirt and wet socks and makes both clean, or one for each combination.

   </details>

2. Why does the robot not put the wet shirt into the suitcase?

   <details><summary>Answer</summary>

   Because packing needs a clean shirt. Without this condition it would do it, and the plan would be shorter.

   </details>

3. Is there another plan with six steps?

   <details><summary>Answer</summary>

   Yes, several. The book can go in first, for example, and washing can come before opening.

   </details>

## Sources

- Fikes and Nilsson, *STRIPS: A New Approach to the Application of Theorem Proving to Problem Solving*, 1971.

---

Classic AI. [All projects](../../index.md)
