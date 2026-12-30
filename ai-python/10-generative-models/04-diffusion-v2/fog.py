"""Takes noise away from pictures, with PyTorch: a network learns to say which part of a foggy picture is fog."""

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


def share(t: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """At time 0 there is only the picture, and at time 1 only fog. In between, both of them are mixed: how much of each?"""
    return (t * torch.pi / 2).cos()[:, None], (t * torch.pi / 2).sin()[:, None]


def learn(net: Painter, x: torch.Tensor, rounds: int = 250, rate: float = 0.002) -> list[float]:
    """Mixes a picture with fog, and asks: what was the fog? Returns the errors."""
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds)
    x = 2 * x - 1                                       # from -1 (white) to 1 (black)
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(x)).split(128):
            t, noise = torch.rand(len(part)), torch.randn(len(part), 64)
            a, b = share(t)
            way.zero_grad()
            loss = (net(a * x[part] + b * noise, t) - noise).square().mean()
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        plan.step()
        history.append(total / len(x))
    return history


@torch.no_grad()
def paint(net: Painter, n: int, steps: int = 40, seed: int = 0) -> list[torch.Tensor]:
    """Begins with pure fog. Each time: which part is fog? Take it away, look at the picture behind it, and add a bit less fog again."""
    z, way = torch.randn(n, 64, generator=torch.Generator().manual_seed(seed)), []
    times = torch.linspace(0.99, 0, steps + 1)
    for now, then in zip(times, times[1:], strict=False):
        (a, b), (c, d) = share(now[None]), share(then[None])
        noise = net(z, now.expand(n))
        picture = ((z - b * noise) / a).clamp(-1, 1)
        noise = (z - a * picture) / b
        z = c * picture + d * noise
        way.append((z + 1) / 2)
    return way
