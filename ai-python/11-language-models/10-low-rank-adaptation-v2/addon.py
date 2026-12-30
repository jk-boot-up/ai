"""Small add-ons for a transformer, with PyTorch: one base model, and several little caps that can be put on."""

import torch
from torch import nn


def codes(seed: int = 7) -> torch.Tensor:
    """Secret codes for 20 letters. The first one is the main job, and the others are related: some letters are swapped."""
    g = torch.Generator().manual_seed(seed)
    main = torch.randperm(20, generator=g)
    out = [main]
    for _ in range(3):
        c, who = main.clone(), torch.randperm(20, generator=g)[:8]
        c[who] = main[who.roll(1)]
        out.append(c)
    return torch.stack(out)


CODES = codes()


def task(k: int, n: int, length: int = 10, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Translate every letter with code k. But a letter that follows the letter 0 is translated twice."""
    x = torch.randint(20, (n, length), generator=torch.Generator().manual_seed(seed))
    y = CODES[k][x]
    after = torch.cat([torch.zeros(n, 1, dtype=torch.bool), x[:, :-1] == 0], 1)
    return x, torch.where(after, CODES[k][y], y)


class WithCap(nn.Module):
    """A linear layer that is frozen, with narrow add-ons beside it. Only the one with the name in `on` works."""

    def __init__(self, old: nn.Linear) -> None:
        super().__init__()
        self.old, self.caps, self.on = old.requires_grad_(False), nn.ModuleDict(), ""

    def add(self, name: str, rank: int, strength: float) -> None:
        down, up = nn.Linear(self.old.in_features, rank, bias=False), nn.Linear(rank, self.old.out_features, bias=False)
        nn.init.zeros_(up.weight)
        self.caps[name] = nn.Sequential(down, up)
        self.strength = strength / rank

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        out = self.old(x)
        return out + self.strength * self.caps[self.on](x) if self.on else out


class Model(nn.Module):
    def __init__(self, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(20, size), nn.Embedding(10, size)
        self.q, self.k, self.v, self.mix = (nn.Linear(size, size) for _ in range(4))
        self.tidy1, self.tidy2, self.tidy3 = (nn.LayerNorm(size) for _ in range(3))
        self.up, self.down, self.out = nn.Linear(size, 4 * size), nn.Linear(4 * size, size), nn.Linear(size, 20)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t = x.shape
        h = self.words(x) + self.places(torch.arange(t))
        z = self.tidy1(h)
        q, k, v = (f(z).view(n, t, 4, -1).transpose(1, 2) for f in (self.q, self.k, self.v))
        h = h + self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, -1))
        h = h + self.down(nn.functional.gelu(self.up(self.tidy2(h))))
        return self.out(self.tidy3(h))


def prepare(m: Model) -> list[WithCap]:
    """Freezes the whole model, and puts a holder for caps on the linear layers."""
    m.requires_grad_(False)
    holders = []
    for name in ("q", "v", "up", "down"):
        holder = WithCap(getattr(m, name))
        setattr(m, name, holder)
        holders.append(holder)
    return holders


def put_on(holders: list[WithCap], name: str) -> None:
    for h in holders:
        h.on = name


def learn(m: nn.Module, k: int, steps: int, rate: float = 0.004, seed: int = 1000, examples: int = 0) -> None:
    """Only what is not frozen learns. With `examples`, there are only so many different rows."""
    way = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    few = task(k, examples, seed=seed) if examples else None
    g = torch.Generator().manual_seed(seed)
    for i in range(steps):
        if few:
            j = torch.randint(examples, (32,), generator=g)
            x, y = few[0][j], few[1][j]
        else:
            x, y = task(k, 64, seed=seed + i)
        way.zero_grad()
        nn.functional.cross_entropy(m(x).flatten(0, 1), y.flatten()).backward()
        way.step()
        plan.step()


@torch.no_grad()
def right(m: nn.Module, k: int) -> float:
    x, y = task(k, 500, seed=1)
    return (m(x).argmax(2) == y).float().mean().item()


def count(m: nn.Module) -> tuple[int, int]:
    """All weights, and those that learn."""
    return sum(p.numel() for p in m.parameters()), sum(p.numel() for p in m.parameters() if p.requires_grad)
