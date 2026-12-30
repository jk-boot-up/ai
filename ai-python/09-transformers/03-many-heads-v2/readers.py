"""Several readers with PyTorch: does more than one help, and who is really needed?"""

import torch
from torch import nn


def cards(n: int, length: int = 16, kinds: int = 8, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Rows of cards, each with a colour (8 kinds) and a shape (8 kinds). For every card there are three questions:
    what is on the card before? What is the shape of the first card of the same colour? And how does the row begin?"""
    g = torch.Generator().manual_seed(seed)
    colour, shape = torch.randint(kinds, (n, length), generator=g), torch.randint(kinds, (n, length), generator=g)
    before = torch.cat([shape[:, :1], shape[:, :-1]], 1)
    same = colour[:, :, None] == colour[:, None]
    first = shape.gather(1, same.int().argmax(2))
    start = colour[:, :1].expand(-1, length)
    return torch.stack([colour, shape], 2), torch.stack([before, first, start], 2)


class Readers(nn.Module):
    """One layer of looking with several heads, and an answer for each of the three questions."""

    def __init__(self, heads: int, size: int = 48, kinds: int = 8, length: int = 16, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.heads, self.kinds = heads, kinds
        self.colour, self.shape, self.place = nn.Embedding(kinds, size), nn.Embedding(kinds, size), nn.Embedding(length, size)
        self.qkv, self.mix = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size, bias=False)
        self.answer = nn.Linear(size, 3 * kinds)
        self.asleep: set[int] = set()

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        n, t, _ = x.shape
        h = self.colour(x[..., 0]) + self.shape(x[..., 1]) + self.place(torch.arange(t))
        q, k, v = self.qkv(h).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        shares = (q @ k.transpose(2, 3) / q.shape[-1] ** 0.5).softmax(3)
        seen = shares @ v
        if self.asleep:
            keep = torch.tensor([float(i not in self.asleep) for i in range(self.heads)])
            seen = seen * keep[:, None, None]
        return self.answer(self.mix(seen.transpose(1, 2).reshape(n, t, -1))).view(n, t, 3, self.kinds), shares


def learn(net: Readers, steps: int = 400, rate: float = 0.005) -> None:
    way = torch.optim.Adam(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, steps)
    for i in range(steps):
        x, y = cards(64, seed=1000 + i)
        way.zero_grad()
        nn.functional.cross_entropy(net(x)[0].flatten(0, 2), y.flatten()).backward()
        way.step()
        plan.step()


@torch.no_grad()
def right(net: Readers, asleep: set[int] | None = None) -> list[float]:
    """The share of right answers for each of the three questions, perhaps with some heads asleep."""
    x, y = cards(300, seed=1)
    net.asleep = asleep or set()
    out = (net(x)[0].argmax(3) == y).float().mean((0, 1)).tolist()
    net.asleep = set()
    return out
