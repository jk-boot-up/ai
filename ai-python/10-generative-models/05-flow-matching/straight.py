"""The straight way from noise to a picture: a network learns only in which direction to go."""

import numpy as np
import torch
from sklearn.datasets import load_digits
from torch import nn


def digits() -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """1,797 handwritten digits with 8 by 8 points, already on this computer. Returns training and test."""
    x, y = load_digits(return_X_y=True)
    order = np.random.default_rng(0).permutation(len(x))
    x, y = torch.tensor(x[order] / 16, dtype=torch.float32), torch.tensor(y[order])
    return x[:1400], y[:1400], x[1400:], y[1400:]


def side_by_side(*pictures: torch.Tensor) -> str:
    """Draws several pictures next to each other with letters."""
    rows = [["".join(" .:oO#"[int(min(max(v, 0), 0.999) * 6)] * 2 for v in row) for row in p.view(8, 8).tolist()] for p in pictures]
    return "\n".join(("  " + "   ".join(r)).rstrip() for r in zip(*rows, strict=True))


class Judge:
    """A strict judge with a file of real digits. A picture counts as clear if it is as close to its most similar real one as real ones are to each other."""

    def __init__(self, x: torch.Tensor, y: torch.Tensor) -> None:
        self.x, self.y = x, y
        d = torch.cdist(x, x).fill_diagonal_(torch.inf)
        self.usual = d.min(1).values.quantile(0.9)

    def sees(self, z: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """For each picture: is it clear, and which digit is it most similar to?"""
        d = torch.cdist(z, self.x).min(1)
        return d.values < self.usual, self.y[d.indices]

    def report(self, z: torch.Tensor) -> tuple[float, int]:
        """The share of clear pictures, and how many different digits are among them (at least one in a hundred)."""
        clear, which = self.sees(z)
        return clear.float().mean().item(), int((torch.bincount(which[clear], minlength=10) >= len(z) / 100).sum())


class Painter(nn.Module):
    """Gets a picture and a time, and says something about each of the 64 points."""

    def __init__(self, inner: int = 256, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.time = nn.Linear(16, inner)
        self.first, self.last = nn.Linear(64, inner), nn.Linear(inner, 64)
        self.blocks = nn.ModuleList(nn.Sequential(nn.LayerNorm(inner), nn.Linear(inner, inner), nn.SiLU(), nn.Linear(inner, inner)) for _ in range(3))

    def forward(self, z: torch.Tensor, t: torch.Tensor) -> torch.Tensor:
        """The time, 0 to 1, becomes the hands of several clocks."""
        angle = t[:, None] * 2.0 ** torch.arange(8) * 1.5
        h = self.first(z) + self.time(torch.cat([angle.sin(), angle.cos()], 1))
        for b in self.blocks:
            h = h + b(h)
        return self.last(h)


def learn(net: Painter, x: torch.Tensor, rounds: int = 250, rate: float = 0.002) -> list[float]:
    """Draws a straight line from a random point to a picture, stands somewhere on it, and asks: in which direction does it go?"""
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds)
    x = 2 * x - 1
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(x)).split(128):
            t, start = torch.rand(len(part)), torch.randn(len(part), 64)
            here = (1 - t[:, None]) * start + t[:, None] * x[part]
            way.zero_grad()
            loss = (net(here, t) - (x[part] - start)).square().mean()
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        plan.step()
        history.append(total / len(x))
    return history


@torch.no_grad()
def walk(net: Painter, z: torch.Tensor, steps: int) -> list[torch.Tensor]:
    """Asks for the direction, takes a step, and asks again."""
    way = [z]
    for i in range(steps):
        way.append(way[-1] + net(way[-1], torch.full((len(z),), i / steps)) / steps)
    return way


def noise(n: int, seed: int = 0) -> torch.Tensor:
    return torch.randn(n, 64, generator=torch.Generator().manual_seed(seed))


def seen(z: torch.Tensor) -> torch.Tensor:
    return ((z + 1) / 2).clamp(0, 1)


def detour(way: list[torch.Tensor]) -> float:
    """How much longer is the way than the straight line from the start to the end? 1 is perfectly straight."""
    length = sum((b - a).norm(dim=1) for a, b in zip(way, way[1:], strict=False))
    return (length / (way[-1] - way[0]).norm(dim=1)).mean().item()


def again(old: Painter, rounds: int = 120, pairs: int = 4000, rate: float = 0.001) -> Painter:
    """Reflow: walks with the finished network, remembers start and end, and learns the straight lines between exactly these pairs."""
    start = noise(pairs, 77)
    end = walk(old, start, 30)[-1]
    net = Painter()
    net.load_state_dict(old.state_dict())
    way = torch.optim.AdamW(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, rounds)
    for _ in range(rounds):
        for part in torch.randperm(pairs).split(256):
            t = torch.rand(len(part))
            a, b = start[part], end[part]
            way.zero_grad()
            (net((1 - t[:, None]) * a + t[:, None] * b, t) - (b - a)).square().mean().backward()
            way.step()
        plan.step()
    return net
