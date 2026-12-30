"""The sliding window with PyTorch: many windows at once, colours, and windows that are learned from examples."""

import torch
from sklearn.datasets import load_sample_image
from torch import nn


def photo(smaller: int = 4) -> torch.Tensor:
    """The palace in colour: one photo, three colours, rows, columns."""
    p = torch.tensor(load_sample_image("china.jpg")).permute(2, 0, 1)[None] / 255
    return nn.functional.avg_pool2d(p, smaller)


def out_size(n: int, window: int, stride: int = 1, edge: int = 0, gap: int = 1) -> int:
    """How many places a window has along one side."""
    return (n + 2 * edge - gap * (window - 1) - 1) // stride + 1


def weights(layer: nn.Module) -> int:
    return sum(p.numel() for p in layer.parameters())


def learn_window(before: torch.Tensor, after: torch.Tensor, steps: int = 300, seed: int = 0) -> tuple[torch.Tensor, float]:
    """Somebody has changed a photo with a secret window. Finds the window from the photo before and after."""
    torch.manual_seed(seed)
    window = nn.Conv2d(1, 1, 3, bias=False)
    way = torch.optim.Adam(window.parameters(), 0.05)
    for _ in range(steps):
        way.zero_grad()
        loss = nn.functional.mse_loss(window(before), after)
        loss.backward()
        way.step()
    return window.weight.detach()[0, 0], loss.item()


def sees(layers: nn.Sequential, size: int = 64) -> int:
    """How wide a piece of the photo one single answer in the middle depends on. Found by asking for the slopes."""
    x = torch.zeros(1, 1, size, size, requires_grad=True)
    y = layers(x)
    y[0, 0, y.shape[2] // 2, y.shape[3] // 2].backward()
    used = x.grad[0, 0].abs().sum(0).nonzero()
    return int(used.max() - used.min()) + 1


def chain(windows: int, size: int = 3, shrink: bool = False) -> nn.Sequential:
    """Several windows, one after another, all of whose weights are 1."""
    parts: list[nn.Module] = []
    for _ in range(windows):
        layer = nn.Conv2d(1, 1, size, padding=size // 2)
        nn.init.ones_(layer.weight)
        parts.append(layer)
        if shrink:
            parts.append(nn.AvgPool2d(2))
    return nn.Sequential(*parts)
