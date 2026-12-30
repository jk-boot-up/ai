"""Stronger attacks on a larger network: many small steps, a chosen goal, a sticker that always works, and a defence that only looks like one."""

from collections.abc import Callable

import numpy as np
import torch
from sklearn.datasets import load_digits
from torch import nn
from torch.nn.functional import cross_entropy

Says = Callable[[torch.Tensor], torch.Tensor]


def digits() -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    d = load_digits()
    order = np.random.default_rng(0).permutation(len(d.target))
    x, y = torch.tensor(d.images[order] / 16, dtype=torch.float32)[:, None], torch.tensor(d.target[order])
    return x[500:], y[500:], x[:500], y[:500]


def network(seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1),
        nn.ReLU(),
        nn.Conv2d(16, 32, 3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Flatten(),
        nn.Linear(512, 64),
        nn.ReLU(),
        nn.Linear(64, 10),
    )


def one_step(net: Says, x: torch.Tensor, y: torch.Tensor, much: float) -> torch.Tensor:
    """The attack that we built by hand: one large step in the worst direction."""
    x = x.clone().requires_grad_()
    way = torch.autograd.grad(cross_entropy(net(x), y), x)[0].sign()
    return (x + much * way).clamp(0, 1).detach()


def many_steps(net: Says, x: torch.Tensor, y: torch.Tensor, much: float, steps: int = 10, goal: int | None = None) -> torch.Tensor:
    """Many small steps. After each one, it looks again, and never goes further than `much` from the original.
    With a goal, it does not run away from the right answer, but towards a wrong one that we have chosen."""
    now, want = x.clone(), y if goal is None else torch.full_like(y, goal)
    for _ in range(steps):
        now.requires_grad_()
        way = torch.autograd.grad(cross_entropy(net(now), want), now)[0].sign() * (1 if goal is None else -1)
        now = (now + much / 4 * way).detach()
        now = torch.min(torch.max(now, x - much), x + much).clamp(0, 1)
    return now


def learn(net: nn.Sequential, x: torch.Tensor, y: torch.Tensor, much: float = 0, rounds: int = 12) -> nn.Sequential:
    """With `much`, it practises only with fooled pictures, made by the strong attack."""
    torch.set_num_threads(1)
    g, step = torch.Generator().manual_seed(0), torch.optim.Adam(net.parameters(), lr=0.002)
    for _ in range(rounds):
        for part in torch.randperm(len(x), generator=g).split(64):
            bx = many_steps(net, x[part], y[part], much, 5) if much else x[part]
            step.zero_grad()
            cross_entropy(net(bx), y[part]).backward()
            step.step()
    return net.eval()


def sticker(net: Says, x: torch.Tensor, y: torch.Tensor, goal: int, size: int = 4, steps: int = 40) -> torch.Tensor:
    """One small square that is stuck onto any picture, and always says the same thing. It is not hidden at all."""
    s = torch.full((1, 1, size, size), 0.5)
    for _ in range(steps):
        s.requires_grad_()
        way = torch.autograd.grad(cross_entropy(net(stick(x, s)), torch.full_like(y, goal)), s)[0]
        s = (s - 0.1 * way.sign()).clamp(0, 1).detach()
    return s


def stick(x: torch.Tensor, s: torch.Tensor) -> torch.Tensor:
    x = x.clone()
    x[:, :, : s.shape[2], : s.shape[3]] = s
    return x


def coarse(net: Says) -> Says:
    """A defence that sounds good: every dot is rounded to black, white or grey first. Tiny changes disappear, and so does the direction."""
    return lambda x: net((x * 2).round() / 2)


def right(net: Says, x: torch.Tensor, y: torch.Tensor) -> float:
    with torch.no_grad():
        return float((net(x).argmax(1) == y).float().mean())
