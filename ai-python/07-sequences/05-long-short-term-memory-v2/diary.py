"""Memories with doors in PyTorch: LSTM, its smaller sister GRU, two layers, and reading from both sides.
The task: predict the electricity a town will need."""

import math

import torch
from torch import nn


def town(hours: int = 24 * 7 * 30, seed: int = 0) -> torch.Tensor:
    """The electricity use of a small town, hour by hour: day and night, weekends, warm and cold weeks, and chance."""
    g = torch.Generator().manual_seed(seed)
    t = torch.arange(hours).float()
    day = 1 - torch.cos(2 * math.pi * (t % 24 - 4) / 24)
    evening = torch.exp(-(((t % 24) - 19) ** 2) / 6)
    weekend = 1 - 0.35 * ((t // 24) % 7 >= 5).float()
    cold = 0.3 * torch.sin(2 * math.pi * t / (24 * 40))
    return (1 + day + evening) * weekend + cold + 0.08 * torch.randn(hours, generator=g)


def windows(series: torch.Tensor, look: int, every: int = 5) -> tuple[torch.Tensor, torch.Tensor]:
    """Many short pieces: `look` hours to read, and the hour that comes next."""
    starts = range(0, len(series) - look, every)
    return torch.stack([series[s : s + look] for s in starts])[:, :, None], torch.stack([series[s + look] for s in starts])


class Reader(nn.Module):
    """Any memory, and one number at the end."""

    def __init__(self, kind: str, size: int = 24, layers: int = 1, both: bool = False, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.memory = {"plain": nn.RNN, "lstm": nn.LSTM, "gru": nn.GRU}[kind](1, size, layers, batch_first=True, bidirectional=both)
        self.answer = nn.Linear(size * (2 if both else 1), 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        out, _ = self.memory(x)
        return x[:, -1, 0] + self.answer(out[:, -1])[:, 0]        # it only has to say what changes


def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 12, rate: float = 0.01, seed: int = 0) -> None:
    way, g = torch.optim.Adam(net.parameters(), rate), torch.Generator().manual_seed(seed)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, rounds)
    for _ in range(rounds):
        for part in torch.randperm(len(y), generator=g).split(32):
            way.zero_grad()
            nn.functional.mse_loss(net(X[part]), y[part]).backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            way.step()
        plan.step()


@torch.no_grad()
def wrong_by(net: nn.Module, X: torch.Tensor, y: torch.Tensor) -> float:
    return (net(X) - y).abs().mean().item()


def dream(net: nn.Module, start: torch.Tensor, hours: int) -> torch.Tensor:
    """Goes on by itself: each guess is read as if it had really happened."""
    x = start.clone()
    for _ in range(hours):                                      # detach, not no_grad: with that, LSTM fails for a single example on some Macs
        x = torch.cat([x, net(x[None, -len(start) :, None]).detach()])
    return x[len(start) :]
