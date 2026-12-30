"""A convolutional network with PyTorch, more examples for free, and a look at what it looks at."""

import torch
from sklearn.datasets import load_digits
from torch import nn


def moved_digits(size: int = 14, seed: int = 0) -> tuple[torch.Tensor, ...]:
    """Handwritten digits at random places on a larger sheet."""
    X, y = load_digits(return_X_y=True)
    g = torch.Generator().manual_seed(seed)
    order = torch.randperm(len(y), generator=g)
    X, y = torch.tensor(X / 16, dtype=torch.float32)[order].view(-1, 8, 8), torch.tensor(y)[order]
    sheet = torch.zeros(len(y), 1, size, size)
    for i, (r, c) in enumerate(torch.randint(size - 7, (len(y), 2), generator=g).tolist()):
        sheet[i, 0, r : r + 8, c : c + 8] = X[i]
    return sheet[:-500], y[:-500], sheet[-500:], y[-500:]


def reader(seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.BatchNorm2d(16), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 32, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(32, 10),
    )


def shake(x: torch.Tensor, g: torch.Generator, turn: float = 0.25, zoom: float = 0.15, move: float = 0.15) -> torch.Tensor:
    """Turns, stretches and moves every picture a little. It stays the same digit, but the network has never seen it."""
    n = len(x)
    a, z = (torch.rand(n, generator=g) * 2 - 1) * turn, 1 + (torch.rand(n, generator=g) * 2 - 1) * zoom
    table = torch.zeros(n, 2, 3)
    table[:, 0, 0], table[:, 0, 1], table[:, 1, 0], table[:, 1, 1] = z * a.cos(), -z * a.sin(), z * a.sin(), z * a.cos()
    table[:, :, 2] = (torch.rand(n, 2, generator=g) * 2 - 1) * move
    return nn.functional.grid_sample(x, nn.functional.affine_grid(table, list(x.shape), align_corners=False), align_corners=False)


def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 25, shaken: bool = False, rate: float = 0.01, seed: int = 0) -> list[float]:
    way = torch.optim.AdamW(net.parameters(), rate)
    steps = rounds * -(-len(y) // 32)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    g, history = torch.Generator().manual_seed(seed), []
    net.train()
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(y), generator=g).split(32):
            way.zero_grad()
            loss = nn.functional.cross_entropy(net(shake(X[part], g) if shaken else X[part]), y[part])
            loss.backward()
            way.step()
            plan.step()
            total += loss.item() * len(part)
        history.append(total / len(y))
    return history


@torch.no_grad()
def right(net: nn.Module, X: torch.Tensor, y: torch.Tensor) -> float:
    net.eval()
    return (net(X).argmax(1) == y).float().mean().item()


@torch.no_grad()
def important(net: nn.Module, x: torch.Tensor, digit: int, size: int = 3) -> torch.Tensor:
    """Covers one small square after another. Where the answer suffers most, there is what the network looks at."""
    net.eval()
    side = x.shape[-1] - size + 1
    covered = x.repeat(side * side, 1, 1, 1)
    for i in range(side * side):
        r, c = divmod(i, side)
        covered[i, :, r : r + size, c : c + size] = 0
    return net(x[None]).softmax(1)[0, digit] - net(covered).softmax(1)[:, digit].view(side, side)
