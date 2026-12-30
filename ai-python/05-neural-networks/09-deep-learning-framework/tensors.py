"""What a deep learning library gives you: tables with any number of dimensions, on any chip, in any precision, and building blocks for networks."""

import torch
from torch import nn


def best_device() -> torch.device:
    """The graphics chip if there is one: cuda from NVIDIA, mps in a Mac. Otherwise the processor."""
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("mps" if torch.backends.mps.is_available() else "cpu")


def memory(t: torch.Tensor) -> int:
    """The size of a table in bytes."""
    return t.numel() * t.element_size()


def same_box(a: torch.Tensor, b: torch.Tensor) -> bool:
    """True if two tables look at the same numbers in memory."""
    return a.untyped_storage().data_ptr() == b.untyped_storage().data_ptr()


class Block(nn.Module):
    """Our own building block: weigh, bend, weigh, and add what came in."""

    def __init__(self, width: int) -> None:
        super().__init__()
        self.inside = nn.Sequential(nn.Linear(width, 2 * width), nn.ReLU(), nn.Linear(2 * width, width))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.inside(x)


class Network(nn.Module):
    """Blocks in a row. The library finds all the weights by itself, however deeply they are nested."""

    def __init__(self, inputs: int, width: int, blocks: int, answers: int) -> None:
        super().__init__()
        self.enter = nn.Linear(inputs, width)
        self.blocks = nn.ModuleList(Block(width) for _ in range(blocks))
        self.answer = nn.Linear(width, answers)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.enter(x)
        for block in self.blocks:
            x = block(x)
        return self.answer(x)


def sizes(net: nn.Module) -> list[tuple[str, int]]:
    """The number of weights in each direct part of a network."""
    return [(name, sum(p.numel() for p in part.parameters())) for name, part in net.named_children()]


def learn(device: torch.device, rounds: int = 100, seed: int = 0) -> list[float]:
    """The same training on any chip: only the network and the data have to be moved there."""
    torch.manual_seed(seed)
    x = torch.randn(256, 8)
    y = (x[:, 0] * x[:, 1] > 0).long()
    net = Network(8, 16, 2, 2).to(device)
    x, y = x.to(device), y.to(device)
    way = torch.optim.Adam(net.parameters(), 0.01)
    history = []
    for _ in range(rounds):
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x), y)
        loss.backward()
        way.step()
        history.append(loss.item())
    return history
