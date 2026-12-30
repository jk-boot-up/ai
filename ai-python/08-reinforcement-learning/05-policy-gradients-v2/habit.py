"""Learning the habit directly, with PyTorch: a small network, a choice of three pushes, and a bonus for staying curious."""

import numpy as np
import torch
from torch import nn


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


class Boat:
    """Another world: a boat on a river, 11 places wide. The current drifts it, and it must reach the landing stage in the middle and stay.
    Three actions: left, stay, right. Points come only on the stage, so most of the time nothing at all is paid."""

    def __init__(self, many: int, seed: int = 0) -> None:
        self.rng, self.many = np.random.default_rng(seed), many

    def play(self, net: nn.Module, steps: int = 20) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        x = self.rng.integers(0, 11, self.many)
        S, A, R = [], [], []
        for _ in range(steps):
            s = torch.nn.functional.one_hot(torch.tensor(x), 11).float()
            with torch.no_grad():
                a = torch.distributions.Categorical(logits=net(s)).sample()
            x = np.clip(x + a.numpy() - 1 + (self.rng.random(self.many) < 0.2), 0, 10)
            S.append(s)
            A.append(a)
            R.append(torch.tensor(x == 5).float())
        return torch.stack(S), torch.stack(A), torch.stack(R)


def network(inputs: int, actions: int, seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(inputs, 32), nn.Tanh(), nn.Linear(32, actions))


def still_to_come(pay: torch.Tensor, patience: float) -> torch.Tensor:
    """What came after each step. The first dimension is time."""
    out, total = torch.zeros_like(pay), torch.zeros_like(pay[0])
    for t in range(len(pay) - 1, -1, -1):
        total = pay[t] + patience * total
        out[t] = total
    return out


def step(net: nn.Module, way: torch.optim.Optimizer, s: torch.Tensor, a: torch.Tensor, good: torch.Tensor, curious: float) -> float:
    """Makes good actions more likely. The bonus keeps the habit from becoming too sure too early. Returns how undecided it is."""
    choice = torch.distributions.Categorical(logits=net(s))
    undecided = choice.entropy().mean()
    way.zero_grad()
    (-(choice.log_prob(a) * good).mean() - curious * undecided).backward()
    way.step()
    return undecided.item()


def learn_boat(curious: float = 0.01, rounds: int = 60, rate: float = 0.02, seed: int = 0) -> tuple[nn.Module, list[float], list[float]]:
    """Compares each step with the average of all boats at the same time."""
    net, world = network(11, 3, seed), Boat(32, seed)
    way, earned, doubt = torch.optim.Adam(net.parameters(), rate), [], []
    for _ in range(rounds):
        s, a, pay = world.play(net)
        came = still_to_come(pay, 0.9)
        good = came - came.mean(dim=1, keepdim=True)
        doubt.append(step(net, way, s.flatten(0, 1), a.flatten(), good.flatten() / (good.std() + 1e-6), curious))
        earned.append(pay.sum(0).mean().item())
    return net, earned, doubt


def learn_pole(rounds: int = 30, many: int = 16, rate: float = 0.02, seed: int = 0) -> list[float]:
    """The pole again, now with a network."""
    net, history = network(4, 2, seed), []
    way, scale = torch.optim.Adam(net.parameters(), rate), torch.tensor([2.4, 3.0, 0.21, 3.0])
    for i in range(rounds):
        world, S, A, alive = Poles(many, seed * 1000 + i), [], [], []
        on = np.ones(many, bool)
        while on.any():
            s = torch.tensor(world.s, dtype=torch.float32) / scale
            with torch.no_grad():
                a = torch.distributions.Categorical(logits=net(s)).sample()
            S.append(s)
            A.append(a)
            alive.append(torch.tensor(on))
            _, _, over = world.act(a.numpy())
            on &= ~over
        s, a, on_ = torch.stack(S), torch.stack(A), torch.stack(alive)
        came = still_to_come(on_.float(), 0.98)[on_]
        step(net, way, s[on_], a[on_], (came - came.mean()) / (came.std() + 1e-6), 0.0)
        history.append(on_.sum(0).float().mean().item())
    return history
