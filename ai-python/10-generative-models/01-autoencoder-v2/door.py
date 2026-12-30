"""The narrow door with PyTorch: a map of all digits, and pictures that become clean again."""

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


class Squeezer(nn.Module):
    def __init__(self, door: int = 12, inner: int = 128, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.pack = nn.Sequential(nn.Linear(64, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, door))
        self.unpack = nn.Sequential(nn.Linear(door, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, 64), nn.Sigmoid())

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.unpack(self.pack(x))


def dirty(x: torch.Tensor, how: float, g: torch.Generator) -> torch.Tensor:
    """Sprinkles noise onto the pictures."""
    return (x + how * torch.randn(x.shape, generator=g)).clamp(0, 1)


def learn(net: Squeezer, x: torch.Tensor, rounds: int = 60, noise: float = 0.0, rate: float = 0.002, seed: int = 0) -> None:
    """With noise, dirty pictures go in, but the goal is always the clean one."""
    g, way = torch.Generator().manual_seed(seed), torch.optim.Adam(net.parameters(), rate)
    for _ in range(rounds):
        for part in torch.randperm(len(x), generator=g).split(64):
            way.zero_grad()
            nn.functional.mse_loss(net(dirty(x[part], noise, g) if noise else x[part]), x[part]).backward()
            way.step()


def off(a: torch.Tensor, b: torch.Tensor) -> float:
    """How far a point is off on average."""
    return (a - b).square().mean(1).sqrt().mean().item()
