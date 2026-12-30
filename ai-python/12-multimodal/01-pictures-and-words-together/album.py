"""Searching photos with a sentence: pictures and words are put on the same map."""

import torch
from torch import nn

COLOURS = {"red": (1, 0.1, 0.1), "green": (0.1, 0.8, 0.2), "blue": (0.2, 0.3, 1), "yellow": (1, 0.9, 0.1), "white": (1, 1, 1)}
SHAPES = ["ball", "box", "cross", "ring", "stick", "triangle"]
PLACES = ["left", "right"]
WORDS = ["<pad>", "a", "the", "photo", "of", "on", "there", "is", "something", *COLOURS, *SHAPES, *PLACES]
NUMBER = {w: i for i, w in enumerate(WORDS)}
SECRET = {("red", "ring"), ("blue", "ball"), ("yellow", "triangle"), ("white", "cross"), ("green", "stick")}     # these never occur in the training
SIDE = 20


def photo(colour: str, shape: str, place: str, g: torch.Generator) -> torch.Tensor:
    """Paints a shape of 20 by 20 dots: always a little larger or smaller, somewhere else, and with noise."""
    size = 3 + 1.5 * torch.rand((), generator=g)
    cx = (5.5 if place == "left" else 13.5) + 2 * torch.rand((), generator=g) - 1
    cy = 9.5 + 6 * torch.rand((), generator=g) - 3
    y, x = torch.meshgrid(torch.arange(SIDE) - cy, torch.arange(SIDE) - cx, indexing="ij")
    far, wide, high = (x**2 + y**2).sqrt(), x.abs(), y.abs()
    there = {"ball": far < size, "box": (wide < size * 0.85) & (high < size * 0.85),
             "cross": ((wide < 1.1) | (high < 1.1)) & (wide < size) & (high < size),
             "ring": (far < size) & (far > size - 1.6),
             "stick": (wide < 1.1) & (high < size), "triangle": (high < size * 0.9) & (wide < (y + size) * 0.55)}[shape]
    return torch.tensor(COLOURS[colour])[:, None, None] * there + 0.12 * torch.randn(3, SIDE, SIDE, generator=g)


def caption(colour: str, shape: str, place: str, g: torch.Generator) -> str:
    """People describe the same thing in different ways, and sometimes leave something out."""
    return [f"a {colour} {shape} on the {place}", f"a photo of a {colour} {shape}", f"there is something {colour} on the {place}", f"the {shape} is {colour}",
            f"on the {place} there is a {shape}"][int(torch.randint(5, (), generator=g))]


def album(n: int, seed: int = 0, secret: bool = False) -> tuple[torch.Tensor, list[tuple[str, str, str]]]:
    """Photos and what is on them. With `secret`, only those combinations that never occur in the training."""
    g, pictures, facts = torch.Generator().manual_seed(seed), [], []
    while len(facts) < n:
        c, s, p = (v[int(torch.randint(len(v), (), generator=g))] for v in (list(COLOURS), SHAPES, PLACES))
        if ((c, s) in SECRET) == secret:
            facts.append((c, s, p))
            pictures.append(photo(c, s, p, g))
    return torch.stack(pictures), facts


def ids(texts: list[str]) -> torch.Tensor:
    rows = [[NUMBER[w] for w in t.split()] for t in texts]
    long = max(map(len, rows))
    return torch.tensor([r + [0] * (long - len(r)) for r in rows])


class Map(nn.Module):
    """One network for pictures and one for sentences. Both answer with a place on the same map: a direction with 32 numbers."""

    def __init__(self, size: int = 32, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.eye = nn.Sequential(nn.Conv2d(3, 24, 5, 2, 2), nn.ReLU(), nn.Conv2d(24, 48, 3, 2, 1), nn.ReLU(), nn.Flatten(),
                                 nn.Linear(48 * 25, 96), nn.ReLU(), nn.Linear(96, size))
        self.words = nn.Embedding(len(WORDS), 48, padding_idx=0)
        self.ear = nn.Sequential(nn.Linear(48, 96), nn.ReLU(), nn.Linear(96, size))
        self.sharp = nn.Parameter(torch.tensor(2.0))

    def see(self, pictures: torch.Tensor) -> torch.Tensor:
        return nn.functional.normalize(self.eye(pictures), dim=1)

    def hear(self, texts: list[str]) -> torch.Tensor:
        x = ids(texts)
        return nn.functional.normalize(self.ear(self.words(x).sum(1) / (x > 0).sum(1, keepdim=True)), dim=1)


def learn(m: Map, pictures: torch.Tensor, facts: list[tuple[str, str, str]], steps: int = 500, handful: int = 64, seed: int = 0) -> list[float]:
    """Each picture is to find its own sentence among all 64, and each sentence its own picture. Nobody says what a ball is."""
    g, way, history = torch.Generator().manual_seed(seed), torch.optim.AdamW(m.parameters(), 0.002), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, 0.002, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(pictures), (handful,), generator=g)
        fit = m.sharp.exp() * m.see(pictures[i]) @ m.hear([caption(*facts[k], g) for k in i.tolist()]).T
        mine = torch.arange(handful)
        loss = (nn.functional.cross_entropy(fit, mine) + nn.functional.cross_entropy(fit.T, mine)) / 2
        way.zero_grad()
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history


@torch.no_grad()
def search(m: Map, pictures: torch.Tensor, sentence: str, best: int = 5) -> list[tuple[int, float]]:
    """The photos that are closest to the sentence on the map."""
    near = (m.see(pictures) @ m.hear([sentence])[0]).topk(best)
    return list(zip(near.indices.tolist(), near.values.tolist(), strict=True))


@torch.no_grad()
def hits(m: Map, pictures: torch.Tensor, facts: list[tuple[str, str, str]], best: int = 5) -> float:
    """Searches for everything that is in the album. How many of the first five photos fit?"""
    out = []
    for c, s in sorted({(c, s) for c, s, _ in facts}):
        out += [facts[i][:2] == (c, s) for i, _ in search(m, pictures, f"a photo of a {c} {s}", best)]
    return sum(out) / len(out)


@torch.no_grad()
def sort_into(m: Map, pictures: torch.Tensor, labels: list[str]) -> torch.Tensor:
    """Sorts photos into drawers that did not exist during the training: each drawer is only a sentence."""
    return (m.see(pictures) @ m.hear(labels).T).argmax(1)
