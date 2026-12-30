"""Bends and starting values with PyTorch: look inside a deep network while it learns, and find the neurons that are asleep."""

import torch
from torch import nn

BENDS = {"sigmoid": nn.Sigmoid, "tanh": nn.Tanh, "relu": nn.ReLU, "gelu": nn.GELU}


def deep(bend: str, start: str = "good", depth: int = 12, width: int = 64, inputs: int = 2, seed: int = 0) -> nn.Sequential:
    """A deep network for yes or no. `start` is good, small or large."""
    torch.manual_seed(seed)
    layers: list[nn.Module] = []
    for i in range(depth):
        line = nn.Linear(inputs if i == 0 else width, width)
        if start == "good":
            if bend in ("relu", "gelu"):
                nn.init.kaiming_normal_(line.weight, nonlinearity="relu")
            else:
                nn.init.xavier_normal_(line.weight)
        else:
            nn.init.normal_(line.weight, std={"small": 0.01, "large": 1.0}[start])
        nn.init.zeros_(line.bias)
        layers += [line, BENDS[bend]()]
    return nn.Sequential(*layers, nn.Linear(width, 1))


def rings(n: int = 256, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """A village and the farms around it."""
    g = torch.Generator().manual_seed(seed)
    y = torch.arange(n) % 2
    r = torch.where(y == 0, 0.8 * torch.rand(n, generator=g), 1.2 + 0.8 * torch.rand(n, generator=g))
    t = 2 * torch.pi * torch.rand(n, generator=g)
    return torch.stack([r * t.cos(), r * t.sin()], 1), y[:, None].float()


def listen(net: nn.Sequential, X: torch.Tensor) -> list[float]:
    """Hangs an ear on every bend, sends the examples through, and returns the strength after each one."""
    heard: list[float] = []
    ears = [m.register_forward_hook(lambda _m, _i, out: heard.append(out.std().item())) for m in net if isinstance(m, tuple(BENDS.values()))]
    with torch.no_grad():
        net(X)
    for ear in ears:
        ear.remove()
    return heard


def blame(net: nn.Sequential, X: torch.Tensor, y: torch.Tensor) -> list[float]:
    """How much slope arrives at the weights of each layer."""
    net.zero_grad()
    nn.functional.binary_cross_entropy_with_logits(net(X), y).backward()
    return [m.weight.grad.norm().item() for m in net if isinstance(m, nn.Linear)]


def asleep(net: nn.Sequential, X: torch.Tensor) -> float:
    """The share of relu neurons that say zero to every single example. They get no blame, so they can never wake up."""
    silent, all_ = 0, 0
    with torch.no_grad():
        for m in net:
            X = m(X)
            if isinstance(m, nn.ReLU):
                silent += int((X == 0).all(dim=0).sum())
                all_ += X.shape[1]
    return silent / all_


def learn(net: nn.Sequential, X: torch.Tensor, y: torch.Tensor, rounds: int = 200, rate: float = 0.05) -> list[float]:
    way = torch.optim.SGD(net.parameters(), lr=rate, momentum=0.9)
    history = []
    for _ in range(rounds):
        way.zero_grad()
        loss = nn.functional.binary_cross_entropy_with_logits(net(X), y)
        loss.backward()
        way.step()
        history.append(loss.item())
    return history
