"""Optimisers and schedules of PyTorch on a real small task: handwritten digits."""

import math

import torch
from sklearn.datasets import load_digits
from torch import nn

WAYS = {
    "plain steps": lambda p, rate: torch.optim.SGD(p, lr=rate),
    "rolling ball": lambda p, rate: torch.optim.SGD(p, lr=rate, momentum=0.9),
    "Adam": lambda p, rate: torch.optim.Adam(p, lr=rate),
    "AdamW": lambda p, rate: torch.optim.AdamW(p, lr=rate, weight_decay=0.05),
}


def digits(seed: int = 0) -> tuple[torch.Tensor, ...]:
    """1,297 digits to learn from, and 500 for the exam."""
    X, y = load_digits(return_X_y=True)
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))
    X, y = torch.tensor(X / 16, dtype=torch.float32)[order], torch.tensor(y)[order]
    return X[:-500], y[:-500], X[-500:], y[-500:]


def network(seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))


def schedule(way: torch.optim.Optimizer, steps: int, warm: int) -> torch.optim.lr_scheduler.LambdaLR:
    """Small steps at first, then full ones, then smaller and smaller along a cosine."""
    def size(i: int) -> float:
        return (i + 1) / warm if i < warm else 0.5 * (1 + math.cos(math.pi * (i - warm) / (steps - warm)))
    return torch.optim.lr_scheduler.LambdaLR(way, size)


def learn(name: str, rate: float, data: tuple[torch.Tensor, ...], rounds: int = 10, batch: int = 32,
          plan: bool = False, seed: int = 0) -> tuple[list[float], float]:
    """Trains with small handfuls. Returns the loss after each round on what it learns from, and the share of right answers in the exam."""
    X, y, X_new, y_new = data
    net = network(seed)
    way = WAYS[name](net.parameters(), rate)
    steps = rounds * math.ceil(len(X) / batch)
    pace = schedule(way, steps, steps // 10) if plan else None
    g = torch.Generator().manual_seed(seed)
    history = []
    for _ in range(rounds):
        for part in torch.randperm(len(X), generator=g).split(batch):
            way.zero_grad()
            nn.functional.cross_entropy(net(X[part]), y[part]).backward()
            way.step()
            if pace:
                pace.step()
        with torch.no_grad():
            history.append(nn.functional.cross_entropy(net(X), y).item())
    with torch.no_grad():
        return history, (net(X_new).argmax(1) == y_new).float().mean().item()
