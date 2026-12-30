"""From finishing sentences to answering questions: a small model first reads about people, and then learns what a question is."""

import random

import torch
from torch import nn

NAMES = ["mia", "tom", "lea", "ben", "ida", "max", "eva", "jon", "zoe", "sam", "uma", "leo", "pia", "kai", "ada", "tim"]
FACTS = {"pet": ["dog", "cat", "parrot", "snake", "horse", "rabbit"],
         "city": ["rome", "paris", "cairo", "lima", "oslo", "tokyo"],
         "job": ["baker", "pilot", "doctor", "painter", "farmer", "judge"]}
SAYS = {"pet": ["{n} has a {v} .", "the {v} of {n} is hungry ."],
        "city": ["{n} lives in {v} .", "in {v} you can meet {n} ."],
        "job": ["{n} works as a {v} .", "the {v} is called {n} ."]}
ASKS = {"pet": "question : which pet has {n} ? answer :",
        "city": "question : where does {n} live ? answer :", "job": "question : what is the job of {n} ? answer :"}
TEXTS = [*NAMES, *sum(FACTS.values(), []), *sum(SAYS.values(), []), *ASKS.values()]
WORDS = ["<pad>", "<end>", *sorted({w for t in TEXTS for w in t.replace("{n}", "").replace("{v}", "").split()})]
NUMBER = {w: i for i, w in enumerate(WORDS)}


def people(seed: int = 0) -> dict[str, dict[str, str]]:
    """Everybody gets a pet, a city and a job."""
    r = random.Random(seed)
    return {n: {k: r.choice(v) for k, v in FACTS.items()} for n in NAMES}


WHO = people()


def books(n: int, seed: int = 0) -> list[str]:
    """Plain sentences about people, six in a row. There is not a single question in them."""
    r = random.Random(seed)
    out = []
    for _ in range(n):
        lines = []
        for _ in range(6):
            name, kind = r.choice(NAMES), r.choice(list(FACTS))
            lines.append(r.choice(SAYS[kind]).format(n=name, v=WHO[name][kind]))
        out.append(" ".join(lines))
    return out


def lessons(names: list[str]) -> list[tuple[str, str]]:
    """Questions and good answers, but only about these people."""
    return [(ASKS[k].format(n=n), f"{WHO[n][k]} <end>") for n in names for k in FACTS]


class Model(nn.Module):
    def __init__(self, size: int = 64, floors: int = 2, heads: int = 4, longest: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(len(WORDS), size, padding_idx=0), nn.Embedding(longest, size)
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(size, heads, 4 * size, 0.0, "gelu", batch_first=True, norm_first=True) for _ in range(floors))
        self.out = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, len(WORDS)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        t = x.shape[1]
        cover = torch.ones(t, t, dtype=torch.bool).triu(1)
        h = self.words(x) + self.places(torch.arange(t))
        for b in self.blocks:
            h = b(h, src_mask=cover)
        return self.out(h)


def ids(text: str) -> list[int]:
    return [NUMBER[w] for w in text.split()]


def read(m: Model, texts: list[str], steps: int = 400, rate: float = 0.004, seed: int = 0) -> float:
    """Pretraining: guess every next word."""
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    rows = [ids(t) for t in texts]
    for _ in range(steps):
        part = [r.choice(rows) for _ in range(48)]
        cut = r.randrange(10)                            # begin somewhere, so that every fact occurs at every place
        x = torch.tensor([p[cut : cut + 21] for p in part])
        way.zero_grad()
        loss = nn.functional.cross_entropy(m(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        way.step()
        plan.step()
    return loss.item()


def teach(m: Model, pairs: list[tuple[str, str]], texts: list[str], steps: int = 120, rate: float = 0.0005, seed: int = 0) -> float:
    """Instruction tuning: only the answer is asked for, and not the question. In between, it goes on reading a little, so that it forgets nothing."""
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), rate)
    rows = [ids(t) for t in texts]
    for _ in range(steps):
        part = r.choices(pairs, k=24)
        x = [ids(q) + ids(a) for q, a in part]
        long = max(map(len, x))
        want = [[-100] * (len(ids(q)) - 1) + ids(a) + [-100] * (long - len(row)) for (q, a), row in zip(part, x, strict=True)]
        x = torch.tensor([row + [0] * (long - len(row)) for row in x])
        y = torch.tensor([w[: long - 1] + [-100] * (long - 1 - len(w)) for w in want])
        book = torch.tensor([r.choice(rows)[:21] for _ in range(24)])
        way.zero_grad()
        loss = nn.functional.cross_entropy(m(x[:, :-1]).flatten(0, 1), y.flatten(), ignore_index=-100)
        (loss + nn.functional.cross_entropy(m(book[:, :-1]).flatten(0, 1), book[:, 1:].flatten())).backward()
        way.step()
    return loss.item()


@torch.no_grad()
def go_on(m: Model, text: str, more: int = 8) -> str:
    """Always the likeliest next word, until it says that it is finished."""
    x = ids(text)
    out = []
    for _ in range(more):
        w = int(m(torch.tensor([x]))[0, -1].argmax())
        if WORDS[w] == "<end>":
            break
        x, out = [*x, w], [*out, WORDS[w]]
    return " ".join(out)


def right(m: Model, names: list[str]) -> float:
    """The share of questions about these people that are answered with exactly the right word."""
    pairs = lessons(names)
    return sum(go_on(m, q) == a.replace(" <end>", "") for q, a in pairs) / len(pairs)
