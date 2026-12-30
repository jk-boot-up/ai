"""The brick with PyTorch: take out one part after the other, and see what is missing."""

import torch
from torch import nn

KINDS = 5
SECRET = torch.randint(10, (KINDS, KINDS, KINDS), generator=torch.Generator().manual_seed(5))


def recipes(n: int, length: int = 12, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """The task: at each place, mix the ingredient here with the two before it. What comes out stands in a secret recipe book.
    For that, one has to look (fetch the other ingredients) and to think (know the recipe). Before the start, there is only ingredient 0."""
    x = torch.randint(KINDS, (n, length), generator=torch.Generator().manual_seed(seed))
    z = torch.cat([torch.zeros(n, 2, dtype=torch.long), x], 1)
    return x, SECRET[z[:, 2:], z[:, 1:-1], z[:, :-2]]


class Block(nn.Module):
    """Look, and then think. Each part may be left out, to see what it is good for."""

    def __init__(self, size: int, heads: int = 4, without: str = "") -> None:
        super().__init__()
        self.without, self.heads = without, heads
        self.tidy1, self.tidy2 = (nn.Identity() if without == "tidying" else nn.LayerNorm(size) for _ in range(2))
        self.qkv, self.mix = nn.Linear(size, 3 * size), nn.Linear(size, size)
        self.think = nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size))

    def look(self, x: torch.Tensor) -> torch.Tensor:
        n, t, size = x.shape
        q, k, v = self.qkv(x).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        return self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, size))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        old = 0 if self.without == "shortcuts" else 1
        if self.without != "looking":
            x = old * x + self.look(self.tidy1(x))
        if self.without != "thinking":
            x = old * x + self.think(self.tidy2(x))
        return x


class Tower(nn.Module):
    def __init__(self, floors: int = 1, size: int = 48, without: str = "", seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(KINDS, size), nn.Embedding(32, size)
        self.blocks = nn.Sequential(*(Block(size, without=without) for _ in range(floors)))
        self.answer = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, 10))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.answer(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1]))))


def learn(net: Tower, steps: int = 400, rate: float = 0.003) -> list[float]:
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = recipes(64, seed=1000 + i)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x).flatten(0, 1), y.flatten())
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history


@torch.no_grad()
def right(net: Tower) -> float:
    x, y = recipes(300, seed=1)
    return (net(x).argmax(2) == y).float().mean().item()
