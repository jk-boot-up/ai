# The Agent Loop

**Your key is gone, and the flat is strange. No plan will help you. But if you look, think, and go on from there, you find it in nine steps.**

![every result decides about the next step](docs/images/think-act-look.svg)

What makes an agent out of a program? Not a big brain, but a loop: think, act, look at the result, and begin again. The result of each step decides about the next one.

Here, you build the loop without any language model. A small seeker looks for a key in a flat that it has never seen. You see why a fixed plan fails, and what a memory and a limit are good for.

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
| **agent** | a program that decides about its next step by itself |
| **environment** | the world in which it acts, here a flat |
| **observation** | what it sees after each step |
| **action** | what it can do: go through a door, or look into something |
| **agent loop** | think, act, look at the result, over and over again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Steps, with p places and r rooms | the hints lead there directly | a part of the places | O(p · r), everything, and all the ways back |
| Time to think about one step | O(1) | O(r) | O(r) |
| Space for the memory | O(p + r) | O(p + r) | O(p + r) |

## The code

From [seeker.py](seeker.py):

```python
class World:
    """The flat. It only shows what is in the room where you are, and what you have looked into."""

    def __init__(self, broken: set[str] = frozenset()) -> None:
        self.room, self.steps, self.broken = "hall", 0, broken

    def look_around(self) -> dict:
        return {"room": self.room, "doors": FLAT[self.room]["doors"], "places": list(FLAT[self.room]["places"])}

    def act(self, action: tuple[str, str]) -> str:
        """Goes through a door, or looks into something. Always says what came of it."""
        self.steps += 1
        what, where = action
        if what == "go" and where in FLAT[self.room]["doors"] and where not in self.broken:
            self.room = where
            return f"now in the {where}"
        if what == "look" and where in FLAT[self.room]["places"]:
            return FLAT[self.room]["places"][where]
        return "that does not work"
```

```python
def act(self, action: tuple[str, str]) -> str:
    """Goes through a door, or looks into something. Always says what came of it."""
    self.steps += 1
    what, where = action
    if what == "go" and where in FLAT[self.room]["doors"] and where not in self.broken:
        self.room = where
        return f"now in the {where}"
    if what == "look" and where in FLAT[self.room]["places"]:
        return FLAT[self.room]["places"][where]
    return "that does not work"
```

```python
class Seeker:
    """Remembers what it has seen, and thinks again before each step."""

    def __init__(self) -> None:
        self.done: set[tuple[str, str]] = set()
        self.map: dict[str, list[str]] = {}
        self.open: dict[str, list[str]] = {}
        self.goal: str | None = None
        self.blocked: set[tuple[str, str]] = set()

    def way(self, start: str, want: Callable[[str], bool]) -> str | None:
        """The first door on the shortest way to a room that is wanted."""
        queue, seen = [(start, None)], {start}
        while queue:
            room, first = queue.pop(0)
            if want(room) and first:
                return first
            for d in self.map.get(room, []):
                if d not in seen and (room, d) not in self.blocked:
                    seen.add(d)
                    queue.append((d, first or d))
        return None

    def think(self, sees: dict) -> tuple[str, tuple[str, str] | None]:
        """Returns a thought and the next action. No action means that it gives up."""
        room = sees["room"]
        self.map[room] = sees["doors"]
        self.open[room] = fresh = [p for p in sees["places"] if (room, p) not in self.done]
        if (
            self.goal
            and self.goal != room
            and (door := self.way(room, lambda r: r == self.goal or (self.goal not in self.map and r not in self.map)))
        ):
            return f"the note points to the {self.goal}", ("go", door)
        if fresh:
            return "I have not looked there yet", ("look", fresh[0])
        door = self.way(room, lambda r: r not in self.map)
        if door:
            return "nothing here, so on to the next room", ("go", door)
        door = self.way(room, lambda r: bool(self.open.get(r)))
        return ("I have left something out", ("go", door)) if door else ("I have looked everywhere", None)

    def learn(self, sees: dict, action: tuple[str, str], result: str) -> None:
        """Looks at the result, and draws a conclusion for the next step."""
        if result == "that does not work":
            self.blocked.add((sees["room"], action[1]))
        if action[0] == "look":
            self.done.add((sees["room"], action[1]))
            self.goal = next((r for word, r in HINTS.items() if word in result), self.goal)
```

```python
def think(self, sees: dict) -> tuple[str, tuple[str, str] | None]:
    """Returns a thought and the next action. No action means that it gives up."""
    room = sees["room"]
    self.map[room] = sees["doors"]
    self.open[room] = fresh = [p for p in sees["places"] if (room, p) not in self.done]
    if (
        self.goal
        and self.goal != room
        and (door := self.way(room, lambda r: r == self.goal or (self.goal not in self.map and r not in self.map)))
    ):
        return f"the note points to the {self.goal}", ("go", door)
    if fresh:
        return "I have not looked there yet", ("look", fresh[0])
    door = self.way(room, lambda r: r not in self.map)
    if door:
        return "nothing here, so on to the next room", ("go", door)
    door = self.way(room, lambda r: bool(self.open.get(r)))
    return ("I have left something out", ("go", door)) if door else ("I have looked everywhere", None)
```

```python
def way(self, start: str, want: Callable[[str], bool]) -> str | None:
    """The first door on the shortest way to a room that is wanted."""
    queue, seen = [(start, None)], {start}
    while queue:
        room, first = queue.pop(0)
        if want(room) and first:
            return first
        for d in self.map.get(room, []):
            if d not in seen and (room, d) not in self.blocked:
                seen.add(d)
                queue.append((d, first or d))
    return None
```

```python
def learn(self, sees: dict, action: tuple[str, str], result: str) -> None:
    """Looks at the result, and draws a conclusion for the next step."""
    if result == "that does not work":
        self.blocked.add((sees["room"], action[1]))
    if action[0] == "look":
        self.done.add((sees["room"], action[1]))
        self.goal = next((r for word, r in HINTS.items() if word in result), self.goal)
```

```python
def loop(world: World, most: int = 20, seeker: Seeker | None = None) -> tuple[bool, list[tuple[str, str, str]]]:
    """The loop itself: look around, think, act, look at the result. Until it is done, or there have been too many steps."""
    s, log = seeker or Seeker(), []
    for _ in range(most):
        sees = world.look_around()
        thought, action = s.think(sees)
        if action is None:
            return False, log
        result = world.act(action)
        s.learn(sees, action, result)
        log.append((thought, " ".join(action), result))
        if result == "the key":
            return True, log
    return False, log
```

```python
def fixed_plan(world: World) -> tuple[bool, int]:
    """Makes a plan at the beginning, and goes through with it, whatever happens: every room in turn, and every place in it."""
    plan = (
        [("look", p) for p in FLAT["hall"]["places"]]
        + [("go", "kitchen")]
        + [("look", p) for p in FLAT["kitchen"]["places"]]
        + [("go", "living room")]
    )
    plan += [("look", p) for p in FLAT["living room"]["places"]] + [("go", "bedroom")] + [("look", p) for p in FLAT["bedroom"]["places"]]
    return any([world.act(a) == "the key" for a in plan]), world.steps
```

| File | What is in it |
| --- | --- |
| [seeker.py](seeker.py) | Think, act, look at the result: somebody looks for a lost key, in a flat they have never seen before. |
| [demo.py](demo.py) | Follows the search for a lost key through a strange flat. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_seeker.py](test_seeker.py) | Tests of the seeker. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Making the whole plan at the beginning | You do not know yet what you will find. Plan one step, and look. |
| Not noticing that something has failed | The result has to be read, above all if it is bad news |
| No limit | Without one, a forgetful agent runs for ever, and with a paid model, that is expensive |

## When to use it, and when not

- **Yes:** If the next step depends on what comes out of this one
- **No:** If the steps are known beforehand. A fixed order is quicker, cheaper, and easier to test.

## Try it yourself

1. Which note leads the seeker to the bedroom?

   <details><summary>Answer</summary>

   The one in the fridge: I was tired, and went to lie down.

   </details>

2. Why did the fixed plan not find the key?

   <details><summary>Answer</summary>

   It wanted to go from the kitchen directly into the living room, but there is no door. After that, every step failed.

   </details>

3. What are the two ways in which the loop can end?

   <details><summary>Answer</summary>

   The goal has been reached, or nothing is left to do. The limit is the emergency brake.

   </details>

## Sources

- Russell and Norvig, *Artificial Intelligence: A Modern Approach*; Yao and others, *ReAct: Synergizing Reasoning and Acting in Language Models*, 2022.

## The same, written in another way

- [02-agent-loop-v2](../02-agent-loop-v2): with the usual library

---

Agents. [All projects](../../index.md)
