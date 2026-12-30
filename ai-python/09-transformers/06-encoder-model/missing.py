"""Fills in missing words. An encoder may look in both directions, and learns a language only by filling gaps."""

import random

import torch
from torch import nn

ANIMALS = {"cat": ("milk", "meows"), "dog": ("bones", "barks"), "cow": ("grass", "moos"),
           "bird": ("seeds", "sings"), "horse": ("hay", "neighs"), "mouse": ("cheese", "squeaks")}
WORDS = ["<pad>", "<gap>", "the", "a", "eats", "likes", "and", "often", "in", "garden", "house", "barn", "it", "always", "very", "loudly", "softly",
         *ANIMALS, *(f for f, _ in ANIMALS.values()), *(s for _, s in ANIMALS.values())]
NUMBER = {w: i for i, w in enumerate(WORDS)}
LONG = 10


def sentence(r: random.Random) -> list[str]:
    """Which food and which sound belong to an animal is never explained. It only shows in the sentences."""
    a = r.choice(list(ANIMALS))
    food, sound = ANIMALS[a]
    place = r.choice(["garden", "house", "barn"])
    return r.choice([
        ["the", a, r.choice(["eats", "likes"]), food, "in", "the", place],
        ["the", a, "often", sound, r.choice(["loudly", "softly"]), "in", "the", place],
        ["in", "the", place, "a", a, sound, "and", "eats", food],
        ["it", "always", "eats", food, "and", sound, "very", r.choice(["loudly", "softly"])],
    ])


def table(sentences: list[list[str]]) -> torch.Tensor:
    return torch.tensor([[NUMBER[w] for w in s] + [0] * (LONG - len(s)) for s in sentences])


def with_gaps(x: torch.Tensor, share: float, g: torch.Generator) -> tuple[torch.Tensor, torch.Tensor]:
    """Covers up some of the words. The answers are only asked for there; everywhere else stands -100."""
    gap = (torch.rand(x.shape, generator=g) < share) & (x != 0)
    return torch.where(gap, NUMBER["<gap>"], x), torch.where(gap, x, -100)


class Encoder(nn.Module):
    """Blocks that look in both directions. With `only_back`, they may only look to the left, as a comparison."""

    def __init__(self, size: int = 64, floors: int = 2, only_back: bool = False, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places, self.only_back = nn.Embedding(len(WORDS), size, padding_idx=0), nn.Embedding(LONG, size), only_back
        layer = nn.TransformerEncoderLayer(size, 4, 2 * size, dropout=0.0, activation="gelu", batch_first=True, norm_first=True)
        self.blocks = nn.TransformerEncoder(layer, floors, nn.LayerNorm(size), enable_nested_tensor=False)
        self.guess = nn.Linear(size, len(WORDS))

    def meaning(self, x: torch.Tensor) -> torch.Tensor:
        """One row of numbers for each word, which knows the whole sentence."""
        t = x.shape[1]
        cover = torch.ones(t, t, dtype=torch.bool).triu(1) if self.only_back else None
        return self.blocks(self.words(x) + self.places(torch.arange(t)), mask=cover, src_key_padding_mask=x == 0)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.guess(self.meaning(x))


def learn(net: Encoder, steps: int = 400, share: float = 0.25, rate: float = 0.003, seed: int = 0) -> list[float]:
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        x, y = with_gaps(table([sentence(r) for _ in range(64)]), share, g)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x).flatten(0, 1), y.flatten(), ignore_index=-100)
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history


@torch.no_grad()
def fill(net: Encoder, text: str, k: int = 3) -> list[tuple[str, float]]:
    """The most likely words for the first gap in the text, which is written as ___."""
    s = [w.replace("___", "<gap>") for w in text.split()]
    p = net(table([s]))[0, s.index("<gap>")].softmax(0).topk(k)
    return [(WORDS[i], v) for v, i in zip(p.values.tolist(), p.indices.tolist(), strict=True)]


@torch.no_grad()
def right(net: Encoder, kind: int, n: int = 400, seed: int = 1) -> float:
    """Covers up one word: the animal (kind 0), its food (1) or its sound (2). Only in sentences in which something else gives it away."""
    r, xs, ys, at = random.Random(seed), [], [], []
    sets = [set(ANIMALS), {f for f, _ in ANIMALS.values()}, {s for _, s in ANIMALS.values()}]
    while len(xs) < n:
        s = sentence(r)
        place = [i for i, w in enumerate(s) if w in sets[kind]]
        if place:
            i = place[0]
            ys.append(NUMBER[s[i]])
            at.append(i)
            xs.append([*s[:i], "<gap>", *s[i + 1 :]])
    out = net(table(xs))[torch.arange(n), torch.tensor(at)].argmax(1)
    return (out == torch.tensor(ys)).float().mean().item()
