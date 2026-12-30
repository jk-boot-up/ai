"""A player and a coach: one acts, and the other says at once whether it was better or worse than expected."""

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


class Team(nn.Module):
    """The player says how likely each push is. The coach says how many points are still to come from here."""

    def __init__(self, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.player = nn.Sequential(nn.Linear(4, 64), nn.Tanh(), nn.Linear(64, 2))
        self.coach = nn.Sequential(nn.Linear(4, 64), nn.Tanh(), nn.Linear(64, 1))

    def forward(self, s: torch.Tensor) -> tuple[torch.distributions.Categorical, torch.Tensor]:
        s = s / SCALE
        return torch.distributions.Categorical(logits=self.player(s)), self.coach(s)[..., 0]


def better_than_expected(said: torch.Tensor, last: torch.Tensor, fell: torch.Tensor, over: torch.Tensor, hope: torch.Tensor,
                         patience: float = 0.98, trust: float = 0.95) -> torch.Tensor:
    """For each step: what came (one point and the new hope) minus what the coach had expected. Later surprises are added, a little weaker each.
    `said`: what the coach said before each step; `hope`: what it says about the state right after it."""
    out, total = torch.zeros_like(said), torch.zeros_like(last)
    for t in range(len(said) - 1, -1, -1):
        surprise = 1 + patience * hope[t] * (1 - fell[t]) - said[t]
        total = surprise + patience * trust * (1 - over[t]) * total
        out[t] = total
    return out


def play(team: Team, world: Poles, steps: int) -> dict[str, torch.Tensor]:
    kept: dict[str, list] = {k: [] for k in ("s", "a", "log", "said", "hope", "fell", "over")}
    for _ in range(steps):
        s = torch.tensor(world.s, dtype=torch.float32)
        with torch.no_grad():
            choice, said = team(s)
            a = choice.sample()
            new, fell, over = world.act(a.numpy())
            hope = team(torch.tensor(new, dtype=torch.float32))[1]
        for k, v in zip(kept, (s, a, choice.log_prob(a), said, hope, torch.tensor(fell).float(), torch.tensor(over).float()), strict=True):
            kept[k].append(v)
    return {k: torch.stack(v) for k, v in kept.items()}


def learn(team: Team, rounds: int = 30, many: int = 16, steps: int = 64, rate: float = 0.005, again: int = 4, limit: float = 0.2, seed: int = 0) -> list[float]:
    """PPO: uses each handful of games several times, but never moves the habit too far in one go."""
    world, way, marks = Poles(many, seed), torch.optim.Adam(team.parameters(), rate), []
    for _ in range(rounds):
        k = play(team, world, steps)
        gain = better_than_expected(k["said"], k["said"][-1], k["fell"], k["over"], k["hope"])
        goal, good = (gain + k["said"]).flatten(), ((gain - gain.mean()) / (gain.std() + 1e-6)).flatten()
        s, a, old = k["s"].flatten(0, 1), k["a"].flatten(), k["log"].flatten()
        for _ in range(again):
            for part in torch.randperm(len(a)).split(256):
                choice, said = team(s[part])
                ratio = (choice.log_prob(a[part]) - old[part]).exp()
                careful = torch.minimum(ratio * good[part], ratio.clamp(1 - limit, 1 + limit) * good[part]).mean()
                way.zero_grad()
                (-careful + 0.005 * nn.functional.smooth_l1_loss(said, goal[part]) * 100 - 0.005 * choice.entropy().mean()).backward()
                nn.utils.clip_grad_norm_(team.parameters(), 0.5)
                way.step()
        marks.append(exam(team))
    return marks


@torch.no_grad()
def exam(team: Team, poles: int = 30, seed: int = 99) -> float:
    """How long does the pole stand on average, at most 200 steps, if the player always takes the likelier push?"""
    world, total, open_ = Poles(poles, seed), np.zeros(poles), np.ones(poles, bool)
    for _ in range(200):
        _, _, over = world.act(team(torch.tensor(world.s, dtype=torch.float32))[0].probs.argmax(1).numpy())
        total += open_
        open_ &= ~over
    return float(total.mean())
