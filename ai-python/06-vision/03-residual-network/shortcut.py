"""Very deep networks with and without a shortcut."""

import torch
from sklearn.datasets import load_digits
from torch import nn


class Block(nn.Module):
    """Two layers of windows. With the shortcut, what came in is added at the end, so the layers only have to learn the difference."""

    def __init__(self, width: int, shortcut: bool) -> None:
        super().__init__()
        self.shortcut = shortcut
        self.one, self.two = nn.Conv2d(width, width, 3, padding=1, bias=False), nn.Conv2d(width, width, 3, padding=1, bias=False)
        self.norm1, self.norm2 = nn.BatchNorm2d(width), nn.BatchNorm2d(width)
        if shortcut:
            nn.init.zeros_(self.norm2.weight)       # at first, every block only passes on what came in

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        y = self.norm2(self.two(self.norm1(self.one(x)).relu()))
        return (x + y if self.shortcut else y).relu()


class Deep(nn.Module):
    """Many equal blocks in a row that read digits of 8 x 8 points."""

    def __init__(self, blocks: int, shortcut: bool, width: int = 8, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.enter = nn.Sequential(nn.Conv2d(1, width, 3, padding=1, stride=2), nn.BatchNorm2d(width), nn.ReLU())
        self.blocks = nn.ModuleList(Block(width, shortcut) for _ in range(blocks))
        self.answer = nn.Linear(width * 16, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.enter(x)
        for b in self.blocks:
            x = b(x)
        return self.answer(x.flatten(1))


def digits(seed: int = 0) -> tuple[torch.Tensor, ...]:
    X, y = load_digits(return_X_y=True)
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))
    X, y = torch.tensor(X / 16, dtype=torch.float32)[order].view(-1, 1, 8, 8), torch.tensor(y)[order]
    return X[:-500], y[:-500], X[-500:], y[-500:]


def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 5, rate: float = 0.02, seed: int = 0) -> list[float]:
    way = torch.optim.SGD(net.parameters(), rate, momentum=0.9)
    g, history = torch.Generator().manual_seed(seed), []
    net.train()
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(y), generator=g).split(64):
            way.zero_grad()
            loss = nn.functional.cross_entropy(net(X[part]), y[part])
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        history.append(total / len(y))
    return history


@torch.no_grad()
def right(net: nn.Module, X: torch.Tensor, y: torch.Tensor) -> float:
    net.eval()
    return (net(X).argmax(1) == y).float().mean().item()


@torch.no_grad()
def leave_out(net: Deep, which: int, X: torch.Tensor, y: torch.Tensor) -> float:
    """How good is the network if one of its blocks is simply skipped?"""
    kept = net.blocks
    net.blocks = nn.ModuleList(b for i, b in enumerate(kept) if i != which)
    mark = right(net, X, y)
    net.blocks = kept
    return mark
