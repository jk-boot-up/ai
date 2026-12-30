"""Balancing a pole with a deep Q-network: a network in place of the table, a memory to practise from, and a calm copy as a goal."""

import copy

import numpy as np
import torch
from torch import nn

SCALE = torch.tensor([2.4, 3.0, 0.21, 3.0])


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


def network(seed: int = 0) -> nn.Sequential:
    """Four numbers in, and out comes how good it is to push left, and how good to push right."""
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(4, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 2))


class Memory:
    """The last few thousand experiences. The oldest ones are overwritten."""

    def __init__(self, room: int = 20_000) -> None:
        self.s, self.new = np.zeros((room, 4), np.float32), np.zeros((room, 4), np.float32)
        self.a, self.fell, self.room, self.n = np.zeros(room, np.int64), np.zeros(room, np.float32), room, 0

    def add(self, s: np.ndarray, a: np.ndarray, new: np.ndarray, fell: np.ndarray) -> None:
        i = np.arange(self.n, self.n + len(a)) % self.room
        self.s[i], self.a[i], self.new[i], self.fell[i] = s, a, new, fell
        self.n += len(a)

    def draw(self, k: int, rng: np.random.Generator) -> list[torch.Tensor]:
        i = rng.integers(0, min(self.n, self.room), k)
        return [torch.from_numpy(t[i]) for t in (self.s, self.a, self.new, self.fell)]


class Player:
    def __init__(self, seed: int = 0, memory: bool = True, calm: bool = True, rate: float = 0.001) -> None:
        self.net, self.rng = network(seed), np.random.default_rng(seed)
        self.goal = copy.deepcopy(self.net)
        self.memory = Memory(20_000 if memory else 16)
        self.calm, self.way = calm, torch.optim.Adam(self.net.parameters(), rate)

    @torch.no_grad()
    def choose(self, s: np.ndarray, curious: float = 0.0) -> np.ndarray:
        best = self.net(torch.tensor(s, dtype=torch.float32) / SCALE).argmax(1).numpy()
        return np.where(self.rng.random(len(s)) < curious, self.rng.integers(0, 2, len(s)), best)

    def practise(self, k: int = 128, patience: float = 0.99) -> None:
        """What should the number have been? One point for standing, plus the best hope afterwards. After a fall, there is no hope."""
        s, a, new, fell = self.memory.draw(k, self.rng)
        with torch.no_grad():
            hope = (self.goal if self.calm else self.net)(new / SCALE).max(1).values
            should = 1 + patience * hope * (1 - fell)
        said = self.net(s / SCALE)[torch.arange(k), a]
        self.way.zero_grad()
        nn.functional.smooth_l1_loss(said, should).backward()
        nn.utils.clip_grad_norm_(self.net.parameters(), 10.0)
        self.way.step()
        with torch.no_grad():                       # the calm copy follows slowly
            for g, p in zip(self.goal.parameters(), self.net.parameters(), strict=True):
                g += 0.01 * (p - g)


def school(player: Player, steps: int = 3000, seed: int = 0, watch: int = 1000) -> list[float]:
    """Sixteen poles at once. Curious at first, and then less and less. Returns the exam marks along the way."""
    world, marks = Poles(16, seed), []
    for i in range(steps):
        curious = max(0.05, 1 - i / (steps * 0.3))
        s = world.s
        a = player.choose(s, curious)
        new, fell, _ = world.act(a)
        player.memory.add(s, a, new, fell)
        if i > 30:
            player.practise()
        if (i + 1) % watch == 0:
            marks.append(exam(player.choose))
    return marks


def exam(choose, poles: int = 50, seed: int = 99) -> float:
    """How many steps does the pole stand on average, at most 200?"""
    world, total, open_ = Poles(poles, seed), np.zeros(poles), np.ones(poles, bool)
    for _ in range(200):
        _, _, over = world.act(choose(world.s))
        total += open_
        open_ &= ~over
    return float(total.mean())
