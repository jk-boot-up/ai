"""Pictures from words: tell the model what to draw, and it draws it out of the noise."""

import torch
from torch import nn

COLOURS = {"red": (1.0, 0.1, 0.1), "green": (0.1, 0.8, 0.2), "blue": (0.1, 0.3, 1.0), "yellow": (1.0, 0.85, 0.0), "black": (0.0, 0.0, 0.0)}
SHAPES = {"square": ["1111", "1111", "1111", "1111"], "cross": ["1001", "0110", "0110", "1001"], "ring": ["0110", "1001", "1001", "0110"],
          "bar": ["0000", "1111", "1111", "0000"], "stick": ["0110", "0110", "0110", "0110"], "corner": ["1000", "1000", "1000", "1111"]}
PLACES = {("top", "left"): (0, 0), ("top", "right"): (0, 5), ("bottom", "left"): (5, 0), ("bottom", "right"): (5, 5)}
WORDS = ["-", "a", "at", "the", *COLOURS, *SHAPES, "top", "bottom", "left", "right"]
NUMBER = {w: i for i, w in enumerate(WORDS)}
SECRET = [("red", "cross"), ("green", "ring"), ("blue", "square"), ("yellow", "corner"), ("black", "bar")]          # these never occur in training
Wish = tuple[str, str, tuple[str, str]]
SIDE, POINTS = 9, 9 * 9 * 3


def all_wishes(secret: bool) -> list[Wish]:
    return [(c, s, p) for c in COLOURS for s in SHAPES for p in PLACES if ((c, s) in SECRET) == secret]


def text(w: Wish) -> str:
    return f"a {w[0]} {w[1]} at the {w[2][0]} {w[2][1]}"


def numbers(texts: list[str]) -> torch.Tensor:
    """The words as numbers. An empty text is seven dashes: no wish at all."""
    return torch.tensor([[NUMBER[t] for t in s.split()] if s else [0] * 7 for s in texts])


def picture(w: Wish) -> torch.Tensor:
    """The clean picture for a wish: 9 by 9 points with three colours, on white."""
    x, (r, c) = torch.ones(SIDE, SIDE, 3), PLACES[w[2]]
    shape = torch.tensor([[int(v) for v in row] for row in SHAPES[w[1]]], dtype=torch.bool)
    x[r : r + 4, c : c + 4][shape] = torch.tensor(COLOURS[w[0]])
    return x.flatten()


class Painter(nn.Module):
    """Reads the wish, and says at every moment in which direction the picture has to change."""

    def __init__(self, inner: int = 256, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.wish = nn.Embedding(len(WORDS), 32), nn.Linear(7 * 32, inner)
        self.time, self.first, self.last = nn.Linear(16, inner), nn.Linear(POINTS, inner), nn.Linear(inner, POINTS)
        self.blocks = nn.ModuleList(nn.Sequential(nn.LayerNorm(inner), nn.Linear(inner, inner), nn.SiLU(), nn.Linear(inner, inner)) for _ in range(3))

    def forward(self, z: torch.Tensor, t: torch.Tensor, words: torch.Tensor) -> torch.Tensor:
        angle = t[:, None] * 2.0 ** torch.arange(8) * 1.5
        told = self.wish(self.words(words).flatten(1)) + self.time(torch.cat([angle.sin(), angle.cos()], 1))
        h = self.first(z)
        for b in self.blocks:
            h = h + b(h + told)
        return self.last(h)


def learn(net: Painter, steps: int = 2000, rate: float = 0.002, seed: int = 0) -> list[float]:
    """Pictures with their descriptions. One in seven descriptions is hidden, so that it also learns what pictures look like in general."""
    g, wishes = torch.Generator().manual_seed(seed), all_wishes(False)
    x, w = torch.stack([picture(v) for v in wishes]) * 2 - 1, numbers([text(v) for v in wishes])
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(x), (128,), generator=g)
        goal = (x[i] * (0.85 + 0.15 * torch.rand(128, 1, generator=g)) + 0.03 * torch.randn(128, POINTS, generator=g))
        told = torch.where(torch.rand(128, 1, generator=g) < 1 / 7, 0, w[i])
        t, start = torch.rand(128, generator=g), torch.randn(128, POINTS, generator=g)
        way.zero_grad()
        loss = (net((1 - t[:, None]) * start + t[:, None] * goal, t, told) - (goal - start)).square().mean()
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history


@torch.no_grad()
def paint(net: Painter, texts: list[str], obey: float = 2.0, steps: int = 20, seed: int = 0) -> torch.Tensor:
    """At every step it asks twice: where to with the wish, and where to without it? And then it goes further in the direction that the wish makes."""
    told, n = numbers(texts), len(texts)
    z = torch.randn(n, POINTS, generator=torch.Generator().manual_seed(seed))
    for i in range(steps):
        t = torch.full((n,), i / steps)
        free, wish = net(z, t, torch.zeros_like(told)), net(z, t, told)
        z = z + (free + obey * (wish - free)) / steps
    return ((z + 1) / 2).clamp(0, 1)


EVERY = all_wishes(False) + all_wishes(True)
CLEAN = torch.stack([picture(w) for w in EVERY])


def recognise(x: torch.Tensor, near: float = 2.5) -> list[Wish | None]:
    """A strict judge: which of all possible pictures is it? None if it is not close to any of them."""
    d = torch.cdist(x, CLEAN).min(1)
    return [EVERY[i] if v < near else None for v, i in zip(d.values.tolist(), d.indices.tolist(), strict=True)]


def drawn(x: torch.Tensor) -> list[str]:
    """The first letter of the nearest colour for each point (k for black), and a dot for white."""
    paper = torch.tensor([(1.0, 1.0, 1.0), *COLOURS.values()])
    return [" ".join(".rgbyk"[int(i)] for i in torch.cdist(row, paper).argmin(1)) for row in x.view(SIDE, SIDE, 3)]
