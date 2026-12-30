"""Places with PyTorch: three ways, trained on short rows and tested on longer ones."""

import torch
from torch import nn


def rows(n: int, length: int, back: int = 3, kinds: int = 10, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """The task: say which number stood `back` places before. Only the distance matters."""
    x = torch.randint(kinds, (n, length), generator=torch.Generator().manual_seed(seed))
    return x, torch.cat([torch.full((n, back), -100), x[:, :-back]], 1)


def clocks(length: int, size: int) -> torch.Tensor:
    speed = 1000.0 ** (-torch.arange(0, size, 2) / size)
    angle = torch.arange(length)[:, None] * speed
    return torch.stack([angle.sin(), angle.cos()], 2).flatten(1)


def turn(x: torch.Tensor) -> torch.Tensor:
    """Turns every pair of numbers by an angle that grows with the place."""
    t, size = x.shape[-2:]
    angle = torch.arange(t)[:, None] * 1000.0 ** (-torch.arange(0, size, 2) / size)
    a, b = x[..., 0::2], x[..., 1::2]
    return torch.stack([a * angle.cos() - b * angle.sin(), a * angle.sin() + b * angle.cos()], -1).flatten(-2)


class Reader(nn.Module):
    """One round of looking back, with places of the given kind: none, learned, clocks or turned."""

    def __init__(self, kind: str, size: int = 64, heads: int = 4, longest: int = 128, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.kind, self.heads = kind, heads
        self.words, self.table = nn.Embedding(10, size), nn.Embedding(longest, size)
        self.qkv, self.mix, self.answer = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size), nn.Linear(size, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t = x.shape
        h = self.words(x)
        if self.kind == "learned":
            h = h + self.table(torch.arange(t))
        elif self.kind == "clocks":
            h = h + clocks(t, h.shape[2])
        q, k, v = self.qkv(h).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        if self.kind == "turned":
            q, k = turn(q), turn(k)
        seen = nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True)
        return self.answer(self.mix(seen.transpose(1, 2).reshape(n, t, -1)))


def learn(net: Reader, steps: int = 400, length: int = 24, rate: float = 0.005) -> None:
    way = torch.optim.Adam(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, steps)
    for i in range(steps):
        x, y = rows(64, length, seed=1000 + i)
        way.zero_grad()
        nn.functional.cross_entropy(net(x).transpose(1, 2), y, ignore_index=-100).backward()
        way.step()
        plan.step()


@torch.no_grad()
def right(net: Reader, length: int, first: int = 3) -> float:
    """The share of right answers from place `first` on."""
    x, y = rows(200, length, seed=1)
    return (net(x).argmax(2) == y)[:, first:].float().mean().item()
