"""Digits that nobody ever wrote: a squeezer whose map has no gaps."""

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


class Inventor(nn.Module):
    """Does not pack a picture into a point, but into a small cloud. `tidy` says how strictly all clouds are pulled to the middle; 0 is a normal squeezer."""

    def __init__(self, door: int = 10, inner: int = 192, tidy: float = 0.15, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.door, self.tidy = door, tidy
        self.pack = nn.Sequential(nn.Linear(64, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, 2 * door))
        self.unpack = nn.Sequential(nn.Linear(door, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, 64), nn.Sigmoid())

    def cloud(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """The middle of the cloud, and the logarithm of its width."""
        return self.pack(x).chunk(2, 1)

    def loss(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """How far off is the picture, and how far are the clouds from the one at the middle with width 1?"""
        middle, width = self.cloud(x)
        code = middle + width.exp() * torch.randn_like(middle) if self.tidy else middle
        off = (self.unpack(code) - x).square().sum(1).mean()
        order = (0.5 * (middle**2 + (2 * width).exp() - 1) - width).sum(1).mean()
        return off, order

    @torch.no_grad()
    def invent(self, n: int, seed: int = 0) -> torch.Tensor:
        """Throws a dice for a place on the map, and unpacks it."""
        return self.unpack(torch.randn(n, self.door, generator=torch.Generator().manual_seed(seed)))


def learn(net: Inventor, x: torch.Tensor, rounds: int = 100, rate: float = 0.002) -> None:
    way = torch.optim.Adam(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, rounds)
    for _ in range(rounds):
        for part in torch.randperm(len(x)).split(64):
            way.zero_grad()
            off, order = net.loss(x[part])
            (off + net.tidy * order).backward()
            way.step()
        plan.step()
