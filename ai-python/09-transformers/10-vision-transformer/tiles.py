"""A picture read as a row of tiles: the transformer looks at handwritten digits."""

import numpy as np
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from torch import nn


def digits() -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """1,797 small pictures with 8 by 8 points, already on this computer. Returns training and test."""
    x, y = load_digits(return_X_y=True)
    a, b, c, d = train_test_split(x.reshape(-1, 8, 8) / 16, y, test_size=0.25, random_state=0, stratify=y)
    return torch.tensor(a, dtype=torch.float32), torch.tensor(c), torch.tensor(b, dtype=torch.float32), torch.tensor(d)


def cut(x: torch.Tensor, side: int = 2) -> torch.Tensor:
    """Cuts every picture into tiles of side by side points, and lays them in a row, line by line."""
    n, h, w = x.shape
    return x.view(n, h // side, side, w // side, side).transpose(2, 3).reshape(n, -1, side * side)


class Viewer(nn.Module):
    """The tiles go into the same blocks as words. An extra one at the front collects what the others have seen, and gives the answer."""

    def __init__(self, side: int = 2, size: int = 48, floors: int = 2, places: bool = True, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.side, self.many = side, (8 // side) ** 2
        self.tile, self.collector = nn.Linear(side * side, size), nn.Parameter(torch.randn(size) * 0.02)
        self.places = nn.Parameter(torch.randn(self.many + 1, size) * 0.1, requires_grad=places)
        if not places:
            self.places.data.zero_()
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(size, 4, 2 * size, 0.1, "gelu", batch_first=True, norm_first=True) for _ in range(floors))
        self.answer = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, 10))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = torch.cat([self.collector.expand(len(x), 1, -1), self.tile(cut(x, self.side))], 1) + self.places
        for b in self.blocks:
            h = b(h)
        return self.answer(h[:, 0])


def learn(net: nn.Module, x: torch.Tensor, y: torch.Tensor, rounds: int = 25, rate: float = 0.004) -> None:
    torch.manual_seed(1)
    g = torch.Generator().manual_seed(1)
    way = torch.optim.AdamW(net.parameters(), rate, weight_decay=0.05)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds * -(-len(x) // 64))
    net.train()
    for _ in range(rounds):
        for part in torch.randperm(len(x), generator=g).split(64):
            way.zero_grad()
            nn.functional.cross_entropy(net(x[part]), y[part]).backward()
            way.step()
            plan.step()
    net.eval()


@torch.no_grad()
def right(net: nn.Module, x: torch.Tensor, y: torch.Tensor) -> float:
    return (net(x).argmax(1) == y).float().mean().item()


@torch.no_grad()
def important(net: Viewer, x: torch.Tensor, y: torch.Tensor) -> np.ndarray:
    """Covers up one tile after the other. How many pictures does it get wrong because of that?"""
    out, per = np.zeros(net.many), 8 // net.side
    for t in range(net.many):
        z, (r, c) = x.clone(), divmod(t, per)
        z[:, r * net.side : (r + 1) * net.side, c * net.side : (c + 1) * net.side] = 0
        out[t] = right(net, x, y) - right(net, z, y)
    return out.reshape(per, per)
