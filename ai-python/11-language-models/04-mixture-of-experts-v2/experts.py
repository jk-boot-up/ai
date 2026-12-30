"""Experts inside a transformer, with PyTorch: the thinking part is split up, and each word goes to only two of many."""

import torch
from torch import nn

RULES = 32


def notes(n: int, length: int = 12, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Every row begins with a sign for one of 32 secret codes. After that, each letter has to be translated with this code."""
    fixed, g = torch.Generator().manual_seed(7), torch.Generator().manual_seed(seed)
    codes = torch.stack([torch.randperm(20, generator=fixed) for _ in range(RULES)])
    which = torch.randint(RULES, (n,), generator=g)
    x = torch.randint(20, (n, length), generator=g)
    return torch.cat([20 + which[:, None], x], 1), torch.cat([torch.full((n, 1), -100), codes[which[:, None], x]], 1)


class Experts(nn.Module):
    """A doorman and many small thinkers. Only those who are asked have to work."""

    def __init__(self, size: int, experts: int, asked: int, inner: int) -> None:
        super().__init__()
        self.door, self.asked = nn.Linear(size, experts, bias=False), asked
        self.thinkers = nn.ModuleList(nn.Sequential(nn.Linear(size, inner), nn.GELU(), nn.Linear(inner, size)) for _ in range(experts))
        self.busy, self.unfair = torch.zeros(experts), torch.zeros(())

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        flat = x.reshape(-1, x.shape[-1])
        points, who = self.door(flat).topk(self.asked, 1)
        share, out = points.softmax(1), torch.zeros_like(flat)
        for e, thinker in enumerate(self.thinkers):
            row, place = (who == e).nonzero(as_tuple=True)
            if len(row):
                out = out.index_add(0, row, share[row, place, None] * thinker(flat[row]))
        everybody = self.door(flat).softmax(1).mean(0)
        self.unfair = len(self.thinkers) * (everybody**2).sum() - 1             # 0 if all are asked equally often
        self.busy = torch.bincount(who.flatten(), minlength=len(self.thinkers)) / who.numel()
        self.who = who.view(*x.shape[:-1], -1)
        return out.view_as(x)


class Model(nn.Module):
    def __init__(self, experts: int = 8, asked: int = 2, inner: int = 6, size: int = 32, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(20 + RULES, size), nn.Embedding(16, size)
        self.look = nn.MultiheadAttention(size, 4, batch_first=True)
        self.tidy1, self.tidy2, self.tidy3 = (nn.LayerNorm(size) for _ in range(3))
        self.think = Experts(size, experts, asked, inner)
        self.out = nn.Linear(size, 20)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        t = x.shape[1]
        h = self.words(x) + self.places(torch.arange(t))
        z = self.tidy1(h)
        h = h + self.look(z, z, z, attn_mask=torch.ones(t, t, dtype=torch.bool).triu(1), need_weights=False)[0]
        return self.out(self.tidy3(h + self.think(self.tidy2(h))))


def learn(m: Model, steps: int = 600, fair: float = 0.05, rate: float = 0.004) -> None:
    way = torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = notes(64, seed=1000 + i)
        way.zero_grad()
        (nn.functional.cross_entropy(m(x).flatten(0, 1), y.flatten(), ignore_index=-100) + fair * m.think.unfair).backward()
        way.step()
        plan.step()


@torch.no_grad()
def right(m: Model) -> float:
    x, y = notes(400, seed=1)
    return (m(x).argmax(2) == y)[:, 1:].float().mean().item()


def used(m: Model) -> tuple[int, int]:
    """All weights of the thinking part, and those that work for one word."""
    one = sum(p.numel() for p in m.think.thinkers[0].parameters())
    door = m.think.door.weight.numel()
    return one * len(m.think.thinkers) + door, one * m.think.asked + door
