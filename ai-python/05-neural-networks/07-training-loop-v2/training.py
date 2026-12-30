"""The training loop with PyTorch: loaders, a loop that you can stop and continue, and a picture of the mistakes."""

import io
from dataclasses import dataclass, field

import torch
from sklearn.datasets import load_digits
from torch import nn
from torch.utils.data import DataLoader, TensorDataset, random_split


def loaders(batch: int = 32, seed: int = 0) -> tuple[DataLoader, DataLoader, DataLoader]:
    """Digits for learning (mixed anew in each round), for watching, and for the exam."""
    X, y = load_digits(return_X_y=True)
    data = TensorDataset(torch.tensor(X / 16, dtype=torch.float32), torch.tensor(y))
    learn, watch, exam = random_split(data, [1197, 300, 300], torch.Generator().manual_seed(seed))
    return DataLoader(learn, batch, shuffle=True, generator=torch.Generator().manual_seed(seed)), DataLoader(watch, 300), DataLoader(exam, 300)


class Reader(nn.Module):
    """A network that reads digits: 64 points in, ten marks out."""

    def __init__(self, hidden: int = 64) -> None:
        super().__init__()
        self.body = nn.Sequential(nn.Linear(64, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU())
        self.answer = nn.Linear(hidden, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.answer(self.body(x))


@dataclass
class Trainer:
    """Everything that belongs to a training, so that it can be stored and continued."""

    net: nn.Module
    rate: float = 0.003
    round: int = 0
    history: list[float] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.way = torch.optim.AdamW(self.net.parameters(), self.rate)

    def one_round(self, data: DataLoader) -> float:
        """The heart of every training: five lines for each handful."""
        self.net.train()
        total = 0.0
        for x, y in data:
            self.way.zero_grad()
            loss = nn.functional.cross_entropy(self.net(x), y)
            loss.backward()
            self.way.step()
            total += loss.item() * len(y)
        self.round += 1
        self.history.append(total / len(data.dataset))
        return self.history[-1]

    def store(self) -> bytes:
        """The weights are not enough: the optimiser has a memory, too."""
        box = io.BytesIO()
        torch.save({"net": self.net.state_dict(), "way": self.way.state_dict(), "round": self.round, "history": self.history}, box)
        return box.getvalue()

    def load(self, stored: bytes) -> None:
        saved = torch.load(io.BytesIO(stored), weights_only=True)
        self.net.load_state_dict(saved["net"])
        self.way.load_state_dict(saved["way"])
        self.round, self.history = saved["round"], saved["history"]


@torch.no_grad()
def examine(net: nn.Module, data: DataLoader) -> tuple[float, float, torch.Tensor]:
    """The surprise, the share of right answers, and a table: how often each digit was read as which."""
    net.eval()
    x, y = next(iter(data))
    marks = net(x)
    table = torch.zeros(10, 10, dtype=torch.long)
    table.index_put_((y, marks.argmax(1)), torch.ones_like(y), accumulate=True)
    return nn.functional.cross_entropy(marks, y).item(), (marks.argmax(1) == y).float().mean().item(), table
