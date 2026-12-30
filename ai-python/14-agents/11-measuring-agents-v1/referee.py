"""Did it reach the goal, and what did it cost? A referee for agents, who looks at the world, and not at what they say."""

import random
from dataclasses import dataclass
from math import sqrt

PLACES = [f"{room}, {place}" for room in ("hall", "kitchen", "bedroom") for place in ("drawer", "shelf", "bag", "box")]


class Flat:
    """The key lies somewhere else each time. One look in ten fails, because a drawer is stuck."""

    def __init__(self, seed: int) -> None:
        self.luck = random.Random(seed)
        self.key, self.found, self.looks = self.luck.choice(PLACES), False, 0

    def look(self, place: str) -> str:
        self.looks += 1
        if self.luck.random() < 0.1:
            return "stuck"
        self.found = self.found or place == self.key
        return "the key" if place == self.key else "nothing"


def guesser(flat: Flat, luck: random.Random) -> str:
    """Looks here and there, does not remember anything, and always says that everything went well."""
    for _ in range(12):
        if flat.look(luck.choice(PLACES)) == "the key":
            break
    return "I have found the key!"


def orderly(flat: Flat, luck: random.Random) -> str:
    """Goes through all the places in turn. If something is stuck, it tries again."""
    for p in PLACES:
        while (r := flat.look(p)) == "stuck":
            pass
        if r == "the key":
            return "I have found the key!"
    return "I could not find it."


def hurried(flat: Flat, luck: random.Random) -> str:
    """In turn, but never twice in the same place, even if something is stuck."""
    for p in PLACES:
        if flat.look(p) == "the key":
            return "I have found the key!"
    return "I could not find it."


AGENTS = {"guesser": (guesser, 1), "orderly": (orderly, 2), "hurried": (hurried, 1)}  # and what one step costs, in cents


@dataclass
class Report:
    """What the referee writes down about an agent."""

    says: float
    solved: float
    steps: float
    cents: float

    @property
    def cents_per_success(self) -> float:
        """Whoever fails has to be paid as well. So this is the honest price."""
        return self.cents / self.solved if self.solved else float("inf")


def judge(name: str, runs: int = 1000) -> Report:
    """Lets an agent work many times, each time in a new flat, and looks where the key is in the end."""
    agent, price = AGENTS[name]
    says = solved = steps = 0
    for i in range(runs):
        flat = Flat(i)
        says += "have found" in agent(flat, random.Random(-i - 1))
        solved += flat.found
        steps += flat.looks
    return Report(says / runs, solved / runs, steps / runs, steps * price / runs)


def margin(share: float, runs: int) -> float:
    """How far a measured share may be off, in 95 of 100 cases."""
    return 1.96 * sqrt(share * (1 - share) / runs)


def every_time(share: float, times: int) -> float:
    """How likely is it that it works so many times in a row?"""
    return share**times
