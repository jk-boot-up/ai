"""Untangling: a network with too few units puts several things into each of them. A helper with many units takes them apart again."""

import torch
from torch import nn
from torch.nn.functional import mse_loss, normalize, relu

THINGS = ["dog", "cat", "bird", "car", "train", "ship", "rain", "snow", "sun", "bread", "soup", "cake"]


def scenes(n: int, seed: int = 0, often: float = 0.08) -> torch.Tensor:
    """What is in a picture? Of the twelve things, most of the time only one or two are there, more or less large."""
    g = torch.Generator().manual_seed(seed)
    return (torch.rand(n, len(THINGS), generator=g) < often) * (0.3 + 0.7 * torch.rand(n, len(THINGS), generator=g))


class Narrow(nn.Module):
    """Twelve things have to go through six units, and come out again on the other side."""

    def __init__(self, units: int = 6) -> None:
        super().__init__()
        torch.manual_seed(0)
        self.w, self.b = nn.Parameter(torch.randn(units, len(THINGS)) * 0.3), nn.Parameter(torch.zeros(len(THINGS)))

    def units(self, x: torch.Tensor) -> torch.Tensor:
        return x @ self.w.T

    def back(self, h: torch.Tensor) -> torch.Tensor:
        return relu(h @ self.w + self.b)

    def learn(self, rounds: int = 3000) -> Narrow:
        torch.set_num_threads(1)
        step = torch.optim.Adam(self.parameters(), lr=0.005)
        for r in range(rounds):
            x = scenes(512, r + 1)
            step.zero_grad()
            mse_loss(self.back(self.units(x)), x).backward()
            step.step()
        return self


class Helper(nn.Module):
    """Many units, but only a few of them may call at the same time: each call costs a little. That forces it to give every thing a unit of its own."""

    def __init__(self, inside: int, many: int = 24) -> None:
        super().__init__()
        torch.manual_seed(1)
        self.out = nn.Parameter(normalize(torch.randn(many, inside), dim=1))
        self.into, self.b = nn.Parameter(self.out.detach().T.clone()), nn.Parameter(torch.zeros(many))

    def calls(self, h: torch.Tensor) -> torch.Tensor:
        return relu(h @ self.into + self.b)

    def back(self, c: torch.Tensor) -> torch.Tensor:
        return c @ normalize(self.out, dim=1)

    def learn(self, net: Narrow, price: float = 0.03, rounds: int = 4000) -> Helper:
        """It never sees what is in the pictures, but only the six numbers inside the network."""
        step = torch.optim.Adam(self.parameters(), lr=0.004)
        for r in range(rounds):
            with torch.no_grad():
                h = net.units(scenes(512, 50_000 + r))
            c = self.calls(h)
            step.zero_grad()
            (((self.back(c) - h) ** 2).sum(1).mean() + price * c.sum(1).mean()).backward()
            step.step()
        return self


def alike(calls: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
    """For each unit and each thing: does the unit call exactly when the thing is there? 1 means always, and 0 means that they have nothing in common."""
    a, b = calls - calls.mean(0), x - x.mean(0)
    return ((a.T @ b) / (a.norm(dim=0)[:, None] * b.norm(dim=0)[None] + 1e-9)).abs()


def own_unit(calls: torch.Tensor, x: torch.Tensor, enough: float = 0.9) -> dict[str, int]:
    """Which things have a unit all to themselves?"""
    a = alike(calls, x)
    return {THINGS[t]: int(a[:, t].argmax()) for t in range(len(THINGS)) if a[:, t].max() > enough}


def share_of(net: Narrow, unit: int, enough: float = 0.4) -> list[str]:
    """What is mixed up in one unit of the narrow network?"""
    w = net.w[unit].detach().abs()
    return [THINGS[i] for i in w.argsort(descending=True) if w[i] > enough * w.max()]


def switch(net: Narrow, helper: Helper, x: torch.Tensor, unit: int, to: float) -> torch.Tensor:
    """Sets one unit of the helper to a value, changes nothing else, and lets the network go on calculating."""
    with torch.no_grad():
        h = net.units(x)
        c = helper.calls(h)
        new = c.clone()
        new[:, unit] = to
        return net.back(h + helper.back(new) - helper.back(c))
