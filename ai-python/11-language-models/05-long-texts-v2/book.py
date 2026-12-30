"""Long texts with PyTorch: a model that practised with short texts gets longer and longer ones."""

import torch
from torch import nn

NAMES, THINGS, FACTS = 40, 20, 6                    # words 0-39 are names, 40-59 are things, 60 is filling, 61 is the question mark


def register(n: int, facts: int, filling: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Texts in which facts are hidden among filling: a name, and right after it a thing. At the end, every name is asked for: which thing belongs to it?"""
    g = torch.Generator().manual_seed(seed)
    long = 2 * facts + filling
    x = torch.full((n, long + 2 * facts), 60)
    who = torch.rand(n, NAMES, generator=g).argsort(1)[:, :facts]
    what = torch.randint(40, 40 + THINGS, (n, facts), generator=g)
    # a random division of the filling between the facts
    gaps = torch.rand(n, facts + filling, generator=g).argsort(1)[:, :facts].sort(1).values + torch.arange(facts)
    x.scatter_(1, gaps, who)
    x.scatter_(1, gaps + 1, what)
    ask = torch.rand(n, facts, generator=g).argsort(1)                     # in which order the questions come
    x[:, long::2], x[:, long + 1 :: 2] = 61, who.gather(1, ask)
    return x, what.gather(1, ask) - 40


def turn(x: torch.Tensor, stretch: float = 1.0) -> torch.Tensor:
    """Rotary places. With `stretch`, a long text is squeezed, so that its places stay within what was practised."""
    t, size = x.shape[-2:]
    angle = (torch.arange(t) / stretch)[:, None] * 1000.0 ** (-torch.arange(0, size, 2) / size)
    a, b = x[..., 0::2], x[..., 1::2]
    return torch.stack([a * angle.cos() - b * angle.sin(), a * angle.sin() + b * angle.cos()], -1).flatten(-2)


class Reader(nn.Module):
    def __init__(self, size: int = 64, heads: int = 4, floors: int = 2, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.heads, self.window, self.stretch = heads, 0, 1.0
        self.words = nn.Embedding(62, size)
        self.floors = nn.ModuleList(
            nn.ModuleDict({"tidy": nn.LayerNorm(size), "qkv": nn.Linear(size, 3 * size, bias=False), "mix": nn.Linear(size, size), "tidy2": nn.LayerNorm(size),
                           "think": nn.Sequential(nn.Linear(size, 2 * size), nn.GELU(), nn.Linear(2 * size, size))}) for _ in range(floors))
        self.out = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, THINGS))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h, (n, t) = self.words(x), x.shape
        cover = None
        if self.window:                                  # nobody looks further back than this
            far = torch.arange(t)[:, None] - torch.arange(t)
            cover = (far >= 0) & (far < self.window)
        for f in self.floors:
            q, k, v = f["qkv"](f["tidy"](h)).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
            q, k = turn(q, self.stretch), turn(k, self.stretch)
            seen = nn.functional.scaled_dot_product_attention(q, k, v, attn_mask=cover, is_causal=cover is None)
            h = h + f["mix"](seen.transpose(1, 2).reshape(n, t, -1))
            h = h + f["think"](f["tidy2"](h))
        return self.out(h[:, -2 * FACTS + 1 :: 2])            # an answer after each of the questions


def learn(m: Reader, steps: int, lengths: tuple[int, ...], rate: float = 0.003, start: int = 1000) -> None:
    """Practises with texts of these lengths in turn."""
    way = torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = register(64, FACTS, lengths[i % len(lengths)] - 4 * FACTS, seed=start + i)
        way.zero_grad()
        nn.functional.cross_entropy(m(x).flatten(0, 1), y.flatten()).backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        plan.step()


@torch.no_grad()
def right(m: Reader, length: int, n: int = 60) -> float:
    x, y = register(n, FACTS, length - 4 * FACTS, seed=5)
    return (torch.cat([m(p) for p in x.split(50)]).argmax(2) == y).float().mean().item()
