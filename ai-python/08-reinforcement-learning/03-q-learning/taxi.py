"""A taxi that learns its town only by driving: a table with one number for each situation and each action."""

import numpy as np

PLACES = {"R": (0, 0), "G": (0, 4), "Y": (4, 0), "B": (4, 4)}
ACTIONS = ["north", "south", "east", "west", "pick up", "set down"]
# walls between two squares that lie side by side
WALLS = {((0, 1), (0, 2)), ((1, 1), (1, 2)), ((3, 0), (3, 1)), ((4, 0), (4, 1)), ((3, 2), (3, 3)), ((4, 2), (4, 3))}


class Town:
    """Where the taxi is, where the guest waits (4 = in the taxi), and where the guest wants to go."""

    situations = 25 * 5 * 4

    def __init__(self, seed: int = 0) -> None:
        self.rng, self.places = np.random.default_rng(seed), list(PLACES.values())

    def new(self) -> int:
        self.r, self.c = map(int, self.rng.integers(0, 5, 2))
        self.guest, self.goal = map(int, self.rng.choice(4, 2, replace=False))
        return self.number()

    def number(self) -> int:
        return ((self.r * 5 + self.c) * 5 + self.guest) * 4 + self.goal

    def act(self, a: int) -> tuple[int, float, bool]:
        """Every step costs 1, a mistake with the guest 10, and arriving brings 20."""
        pay, done, here = -1.0, False, (self.r, self.c)
        if a < 4:
            to = (self.r + (a == 1) - (a == 0), self.c + (a == 2) - (a == 3))
            if 0 <= to[0] < 5 and 0 <= to[1] < 5 and (here, to) not in WALLS and (to, here) not in WALLS:
                self.r, self.c = to
        elif a == 4 and self.guest < 4 and here == self.places[self.guest]:
            self.guest = 4
        elif a == 5 and self.guest == 4 and here == self.places[self.goal]:
            pay, done = 20.0, True
        else:
            pay = -10.0
        return self.number(), pay, done


class Driver:
    """Learns how good each action is in each situation: a bit of the old number, and a bit of what has just been seen."""

    def __init__(self, seed: int = 0, step: float = 0.5, patience: float = 0.95) -> None:
        self.q = np.zeros((Town.situations, len(ACTIONS)))
        self.rng, self.step, self.patience = np.random.default_rng(seed), step, patience

    def choose(self, s: int, curious: float = 0.0) -> int:
        return int(self.rng.integers(6)) if self.rng.random() < curious else int(self.q[s].argmax())

    def learn(self, s: int, a: int, pay: float, new: int, done: bool) -> float:
        """What it got, plus the best it can hope for from there. Returns how surprised it was."""
        hope = pay + (0 if done else self.patience * self.q[new].max())
        surprise = hope - self.q[s, a]
        self.q[s, a] += self.step * surprise
        return surprise


def drive(town: Town, driver: Driver, curious: float = 0.0, learning: bool = False, longest: int = 200) -> tuple[float, int]:
    """One ride. Returns what was earned, and the number of steps."""
    s, earned = town.new(), 0.0
    for i in range(longest):
        a = driver.choose(s, curious)
        new, pay, done = town.act(a)
        if learning:
            driver.learn(s, a, pay, new, done)
        earned, s = earned + pay, new
        if done:
            return earned, i + 1
    return earned, longest


def school(rides: int, seed: int = 0, curious: float = 0.1) -> tuple[Driver, list[float]]:
    town, driver = Town(seed), Driver(seed)
    return driver, [drive(town, driver, curious, True)[0] for _ in range(rides)]


def exam(driver: Driver, rides: int = 300, seed: int = 99) -> tuple[float, float]:
    """Without curiosity and without learning: the average earning, and the average number of steps."""
    town = Town(seed)
    done = [drive(town, driver) for _ in range(rides)]
    return float(np.mean([e for e, _ in done])), float(np.mean([n for _, n in done]))
