"""Think, act, look at the result: somebody looks for a lost key, in a flat they have never seen before."""

from collections.abc import Callable

FLAT = {
    "hall": {"doors": ["kitchen", "living room"], "places": {"coat": "a note: I had it when I was cooking", "shoe rack": "nothing"}},
    "kitchen": {"doors": ["hall"], "places": {"drawer": "spoons", "fridge": "a note: I was tired, and went to lie down", "sink": "nothing"}},
    "living room": {"doors": ["hall", "bedroom"], "places": {"sofa": "a coin", "shelf": "books"}},
    "bedroom": {"doors": ["living room"], "places": {"bed": "nothing", "bedside table": "the key", "wardrobe": "jackets"}},
}
HINTS = {"cooking": "kitchen", "lie down": "bedroom"}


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


class Forgetful(Seeker):
    """Never remembers what it has done."""

    def learn(self, sees: dict, action: tuple[str, str], result: str) -> None:
        return None
