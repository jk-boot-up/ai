"""Learning the habit directly, by hand: do more of what went well, and less of what went badly."""

import numpy as np


class Poles:
    """Many carts at once, each with a pole that must not fall. Four numbers: place, speed, angle, speed of the angle."""

    def __init__(self, many: int = 1, seed: int = 0, longest: int = 200) -> None:
        self.rng, self.many, self.longest = np.random.default_rng(seed), many, longest
        self.s, self.age = self.fresh(many), np.zeros(many, int)

    def fresh(self, n: int) -> np.ndarray:
        return self.rng.uniform(-0.05, 0.05, (n, 4))

    def act(self, right: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Pushes each cart to the left or right for a fiftieth of a second. Returns the new state, which poles fell, and which are over.
        Carts that are over begin anew by themselves, and `self.s` is then their new start."""
        x, v, a, w = self.s.T
        push = np.where(right, 10.0, -10.0)
        t = (push + 0.05 * w**2 * np.sin(a)) / 1.1
        turn = (9.8 * np.sin(a) - np.cos(a) * t) / (0.5 * (4 / 3 - 0.1 * np.cos(a) ** 2 / 1.1))
        faster = t - 0.05 * turn * np.cos(a) / 1.1
        after = np.stack([x + 0.02 * v, v + 0.02 * faster, a + 0.02 * w, w + 0.02 * turn], 1)
        self.age += 1
        fell = (np.abs(after[:, 0]) > 2.4) | (np.abs(after[:, 2]) > 0.2095)
        over = fell | (self.age >= self.longest)
        self.s = np.where(over[:, None], self.fresh(self.many), after)
        self.age = np.where(over, 0, self.age)
        return after, fell, over


def features(s: np.ndarray) -> np.ndarray:
    """The four numbers, made about equally large."""
    return s / np.array([2.4, 3.0, 0.21, 3.0])


class Habit:
    """Only four weights. They say how likely it is to push to the right."""

    def __init__(self, seed: int = 0) -> None:
        self.w, self.rng = np.zeros(4), np.random.default_rng(seed)

    def chance(self, s: np.ndarray) -> np.ndarray:
        return 1 / (1 + np.exp(-np.clip(features(s) @ self.w, -30, 30)))

    def choose(self, s: np.ndarray) -> np.ndarray:
        """Throws a dice with this chance. So it tries things out by itself."""
        return self.rng.random(len(s)) < self.chance(s)

    def more_of_it(self, s: np.ndarray, right: np.ndarray) -> np.ndarray:
        """In which direction do the weights have to go so that exactly this push becomes more likely?"""
        return (right - self.chance(s))[:, None] * features(s)


def games(habit: Habit, many: int, seed: int, longest: int = 200) -> tuple[list[np.ndarray], list[np.ndarray]]:
    """Plays many games to the end. Returns the states and the pushes of each game."""
    world, S, A, end = Poles(many, seed, longest), [], [], np.full(many, longest)
    for t in range(longest):
        s, a = world.s, habit.choose(world.s)
        _, _, over = world.act(a)
        S.append(s)
        A.append(a)
        end = np.where(over & (end == longest), t + 1, end)
        if (end <= t + 1).all():
            break
    S, A = np.array(S), np.array(A)
    return [S[: end[i], i] for i in range(many)], [A[: end[i], i] for i in range(many)]


def still_to_come(length: int, patience: float) -> np.ndarray:
    """For each push: how many points came afterwards? Later ones count a little less."""
    out, total = np.empty(length), 0.0
    for t in range(length - 1, -1, -1):
        total = 1 + patience * total
        out[t] = total
    return out


def learn(habit: Habit, rounds: int = 40, many: int = 20, rate: float = 10.0, patience: float = 0.98, compare: bool = True, seed: int = 0) -> list[float]:
    """After each round of games, every push is made more or less likely. With `compare`, only what was better than average counts as good."""
    history = []
    for i in range(rounds):
        S, A = games(habit, many, seed * 1000 + i)
        came = [still_to_come(len(s), patience) for s in S]
        good = np.concatenate(came)
        if compare:
            good = (good - good.mean()) / (good.std() + 1e-8)
        else:
            good = good / 20
        habit.w += rate * (good[:, None] * habit.more_of_it(np.concatenate(S), np.concatenate(A))).mean(axis=0)
        history.append(float(np.mean([len(s) for s in S])))
    return history
