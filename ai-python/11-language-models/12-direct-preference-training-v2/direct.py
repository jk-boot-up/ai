"""Learning from comparisons without a separate judge, with PyTorch: the small model that does sums learns directly from what people like better."""

import copy
import random

import torch
from torch import nn

WORDS = ["<end>", "+", "=", "hello", "it", "is", "well", "um", "thanks", *(str(i) for i in range(10))]
NUMBER = {w: i for i, w in enumerate(WORDS)}
ASK, LONG = 4, 12                                    # four words of question, and at most twelve of answer


def question(r: random.Random) -> str:
    a = r.randint(0, 9)
    return f"{a} + {r.randint(0, 9 - a)} ="


def chat(r: random.Random) -> tuple[str, str]:
    """How people answer on average: sometimes politely, sometimes with um, and wrong in every third case."""
    q = question(r)
    right = int(q[0]) + int(q[4])
    c = right if r.random() < 0.67 else r.randint(0, 9)
    a = ["hello"] * (r.random() < 0.4) + [r.choice(["well", "um"]) for _ in range(r.choice([0, 0, 1, 2]))] + ["it", "is", str(c)]
    return q, " ".join(a + ["thanks"] * (r.random() < 0.4))


def joy(q: str, a: str) -> float:
    """The secret taste of people. The model never gets to see this, but only which of two answers they prefer."""
    w = a.split()
    numbers = [x for x in w if x.isdigit()]
    out = 2.0 * (numbers == [str(int(q[0]) + int(q[4]))] and "it is" in a)
    out += 0.7 * (w[:1] == ["hello"]) + 0.7 * (w[-1:] == ["thanks"])
    return out - 0.6 * sum(x in ("well", "um") for x in w) - 1.0 * (w.count("hello") > 1) - 1.0 * (w.count("thanks") > 1) - 0.2 * max(len(w) - 5, 0)


class Model(nn.Module):
    """A small transformer that writes the next word."""

    def __init__(self, size: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(ASK + LONG + 1, size)
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(size, 4, 3 * size, 0.0, "gelu", batch_first=True, norm_first=True) for _ in range(2))
        self.out = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, len(WORDS)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        t = x.shape[1]
        h = self.words(x) + self.places(torch.arange(t))
        for b in self.blocks:
            h = b(h, src_mask=torch.ones(t, t, dtype=torch.bool).triu(1))
        return self.out(h)


def rows(pairs: list[tuple[str, str]]) -> tuple[torch.Tensor, torch.Tensor]:
    """Question and answer as numbers, filled up with <end>. The second result says where the answer is, up to and including its end."""
    x = torch.zeros(len(pairs), ASK + LONG + 1, dtype=torch.long)
    for i, (q, a) in enumerate(pairs):
        n = [NUMBER[w] for w in f"{q} {a}".split()]
        x[i, : len(n)] = torch.tensor(n)
    return x, where_answer(x)


def where_answer(x: torch.Tensor) -> torch.Tensor:
    ended = (x[:, ASK:] == 0).int().cumsum(1)
    return torch.cat([torch.zeros(len(x), ASK, dtype=torch.bool), (ended == 0) | ((ended == 1) & (x[:, ASK:] == 0))], 1)


def chances(m: Model, x: torch.Tensor) -> torch.Tensor:
    """The logarithm of the chance of each word."""
    return torch.cat([torch.zeros(len(x), 1), m(x[:, :-1]).log_softmax(2).gather(2, x[:, 1:, None])[..., 0]], 1)


def read(m: Model, steps: int = 400, seed: int = 0) -> None:
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), 0.004)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, 0.004, total_steps=steps)
    for _ in range(steps):
        x, a = rows([chat(r) for _ in range(64)])
        way.zero_grad()
        (-(chances(m, x) * a).sum() / a.sum()).backward()
        way.step()
        plan.step()


@torch.no_grad()
def answer(m: Model, questions: list[str], seed: int = 0) -> torch.Tensor:
    """Answers all questions at the same time, word by word."""
    g = torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[w] for w in q.split()] for q in questions])
    for _ in range(LONG):
        x = torch.cat([x, torch.multinomial(m(x)[:, -1].softmax(1), 1, generator=g)], 1)
    x = torch.cat([x, torch.zeros(len(x), 1, dtype=torch.long)], 1)
    return x * where_answer(x) + x * (torch.arange(x.shape[1]) < ASK)


def text(row: torch.Tensor) -> tuple[str, str]:
    w = [WORDS[i] for i in row.tolist()]
    return " ".join(w[:ASK]), " ".join(w[ASK:]).split("<end>")[0].strip()


def ask_people(m: Model, n: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """The model answers each question twice, and somebody says which answer they like better. They are not always sure.
    If both are equally good, the pair is left out."""
    r = random.Random(seed)
    qs = [question(r) for _ in range(n)]
    a, b = answer(m, qs, seed), answer(m, qs, seed + 1)
    lead = torch.tensor([joy(*text(p)) - joy(*text(q)) for p, q in zip(a, b, strict=True)])
    a, b, lead = a[lead.abs() > 0.1], b[lead.abs() > 0.1], lead[lead.abs() > 0.1]
    first = torch.tensor([r.random() < 1 / (1 + 2.718 ** (-3 * d)) for d in lead.tolist()])[:, None]
    return torch.where(first, a, b), torch.where(first, b, a)


def whole(m: Model, x: torch.Tensor) -> torch.Tensor:
    """The logarithm of the chance of the whole answer."""
    return (chances(m, x) * where_answer(x)).sum(1)


def direct(m: Model, liked: torch.Tensor, other: torch.Tensor, leash: float = 0.3, steps: int = 120, seed: int = 0) -> tuple[Model, list[float]]:
    """Direct preference optimisation: the liked answer is to gain more than the other one, compared with the old model."""
    old, m, g = m, copy.deepcopy(m), torch.Generator().manual_seed(seed)
    with torch.no_grad():
        before = whole(old, liked) - whole(old, other)
    way, history = torch.optim.AdamW(m.parameters(), 0.0005, weight_decay=0.0), []
    for _ in range(steps):
        i = torch.randint(len(liked), (64,), generator=g)
        lead = whole(m, liked[i]) - whole(m, other[i]) - before[i]
        loss = -nn.functional.logsigmoid(leash * lead).mean()
        way.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        history.append(loss.item())
    return m, history


@torch.no_grad()
def look(m: Model, old: Model, n: int = 500) -> tuple[float, float, float]:
    """The joy of people, the share of right answers, and how far it has moved away from the old model."""
    r = random.Random(77)
    x = answer(m, [question(r) for _ in range(n)], 77)
    t = [text(p) for p in x]
    return sum(joy(q, a) for q, a in t) / n, sum(f"it is {int(q[0]) + int(q[4])}" in a for q, a in t) / n, (whole(m, x) - whole(old, x)).mean().item()
