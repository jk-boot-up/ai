"""Bigger model or more text? The same question for real little language models."""

import math
from pydoc_data.topics import topics

import torch
from torch import nn


def letters() -> tuple[torch.Tensor, torch.Tensor, int]:
    """The manual of Python as a long row of letters. Returns training, a secret part, and how many different letters there are."""
    text = " ".join(" ".join(topics[k].split()) for k in sorted(topics)).lower()
    known = sorted(set(text))
    x = torch.tensor([known.index(c) for c in text])
    return x[:-40_000], x[-40_000:], len(known)


class Model(nn.Module):
    """Looks at the last 16 letters, and guesses the next one. `size` decides how large it is."""

    def __init__(self, kinds: int, size: int, back: int = 16, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.back = back
        self.letters = nn.Embedding(kinds, 16)
        self.think = nn.Sequential(nn.Linear(16 * back, size), nn.GELU(), nn.Linear(size, size), nn.GELU(), nn.Linear(size, kinds))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.think(self.letters(x).flatten(1))


def weights(m: nn.Module) -> int:
    return sum(p.numel() for p in m.parameters())


def train(m: Model, text: torch.Tensor, secret: torch.Tensor, steps: int, handful: int = 256, rate: float = 0.003) -> float:
    """Trains, and returns the surprise at the secret part. The number of letters read is steps times handful."""
    g, way = torch.Generator().manual_seed(0), torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps, pct_start=0.1)
    look = torch.arange(m.back + 1)
    for _ in range(steps):
        part = text[torch.randint(len(text) - m.back - 1, (handful, 1), generator=g) + look]
        way.zero_grad()
        nn.functional.cross_entropy(m(part[:, :-1]), part[:, -1]).backward()
        way.step()
        plan.step()
    with torch.no_grad():
        part = secret[torch.arange(0, len(secret) - m.back - 1, 5)[:, None] + look]
        return nn.functional.cross_entropy(m(part[:, :-1]), part[:, -1]).item()


def rule(size: list[int], loss: list[float], floor: float) -> tuple[float, float]:
    """Fits loss = floor + a / size^b. Something always remains that nobody can guess: the floor."""
    x, y = torch.tensor(size, dtype=torch.float64).log(), (torch.tensor(loss, dtype=torch.float64) - floor).log()
    b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    return math.exp((y.mean() - b * x.mean()).item()), -b.item()
