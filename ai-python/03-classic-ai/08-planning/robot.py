"""A robot that plans: actions with conditions and effects, and a search for the right order."""

from collections import deque
from dataclasses import dataclass

World = frozenset[str]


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


def check(start: World, goal: World, steps: list[Action]) -> bool:
    """Plays the plan step by step. True if every step is possible and the goal is reached."""
    world = start
    for action in steps:
        if not action.possible(world):
            return False
        world = action.after(world)
    return goal <= world


def suitcase_actions(things: list[str]) -> list[Action]:
    """What the robot can do: open, close, wash, dry and pack."""
    f = frozenset
    actions = [Action("open the suitcase", f(), f({"suitcase open"}), f({"suitcase closed"}), f({"suitcase open"})),
               Action("close the suitcase", f({"suitcase open"}), f({"suitcase closed"}), f({"suitcase open"}))]
    for thing in things:
        actions += [Action(f"wash the {thing}", f({f"{thing} dirty"}), f({f"{thing} wet"}), f({f"{thing} dirty"})),
                    Action(f"dry the {thing}", f({f"{thing} wet"}), f({f"{thing} clean"}), f({f"{thing} wet"})),
                    Action(f"pack the {thing}", f({f"{thing} clean", "suitcase open"}), f({f"{thing} packed"}), f({f"{thing} clean"}))]
    return actions
