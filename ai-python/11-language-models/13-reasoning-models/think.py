"""Thinking before answering, and rewards for right answers: a small model discovers that notes are worth it."""

import copy
import random

import torch
from torch import nn

WORDS = ["<end>", "=", "so", *(str(i) for i in range(10))]          # digits stand at 3 + digit
DIGITS = 6
LONG = 2 * DIGITS + 3


def question(r: random.Random) -> list[int]:
    return [r.randint(0, 9) for _ in range(DIGITS)]


def solution(q: list[int]) -> int:
    """The last digit of the sum."""
    return sum(q) % 10


def notes(q: list[int]) -> list[int]:
    """Adds up one after the other: each number is the last digit of the sum so far."""
    out, s = [], q[0]
    for d in q[1:]:
        s = (s + d) % 10
        out.append(s)
    return out


def written(q: list[int], think: bool, slip: float = 0.0, r: random.Random | None = None) -> list[int]:
    """question = [notes] so answer <end>. With `slip`, there is a mistake in the notes from time to time."""
    n, a = notes(q), solution(q)
    if think and r and r.random() < slip:
        i = r.randrange(len(n))
        n[i:] = [(v + r.randint(1, 9)) % 10 for v in n[i:]]
        a = n[-1]
    return [3 + d for d in q] + [1] + ([3 + v for v in n] if think else []) + [2, 3 + a, 0]


class Model(nn.Module):
    def __init__(self, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(LONG + 1, size)
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(size, 4, 4 * size, 0.0, "gelu", batch_first=True, norm_first=True) for _ in range(2))
        self.out = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, len(WORDS)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        t = x.shape[1]
        h = self.words(x) + self.places(torch.arange(t))
        for b in self.blocks:
            h = b(h, src_mask=torch.ones(t, t, dtype=torch.bool).triu(1))
        return self.out(h)


def after(x: torch.Tensor) -> torch.Tensor:
    """Which places belong to the answer, including its end?"""
    ended = (x[:, DIGITS + 1 :] == 0).int().cumsum(1)
    return torch.cat([torch.zeros(len(x), DIGITS + 1, dtype=torch.bool), (ended == 0) | ((ended == 1) & (x[:, DIGITS + 1 :] == 0))], 1)


def chances(m: Model, x: torch.Tensor) -> torch.Tensor:
    return torch.cat([torch.zeros(len(x), 1), m(x[:, :-1]).log_softmax(2).gather(2, x[:, 1:, None])[..., 0]], 1)


def read(m: Model, thinkers: float, steps: int, slip: float = 0.0, seed: int = 0, rate: float = 0.003) -> None:
    """Reads solved exercises. `thinkers` is the share of those that show their notes."""
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        rows = [written(question(r), r.random() < thinkers, slip, r) for _ in range(64)]
        x = torch.tensor([row + [0] * (LONG - len(row)) for row in rows])
        a = after(x)
        way.zero_grad()
        (-(chances(m, x) * a).sum() / a.sum()).backward()
        way.step()
        plan.step()


@torch.no_grad()
def answer(m: Model, qs: list[list[int]], seed: int = 0, warmth: float = 1.0) -> torch.Tensor:
    g = torch.Generator().manual_seed(seed)
    x = torch.tensor([[3 + d for d in q] + [1] for q in qs])
    for _ in range(LONG - DIGITS - 1):
        x = torch.cat([x, torch.multinomial((m(x)[:, -1] / warmth).softmax(1), 1, generator=g)], 1)
    inside = after(x) | (torch.arange(LONG) <= DIGITS)
    return x * inside


def final(row: list[int]) -> int | None:
    """The digit after the word "so", or None if there is no proper answer."""
    rest = row[DIGITS + 1 :]
    if 2 in rest:
        i = rest.index(2)
        if i + 2 < len(rest) + 1 and i + 1 < len(rest) and rest[i + 1] >= 3 and rest[i + 2 : i + 3] in ([0], []):
            return rest[i + 1] - 3
    return None


def reward(m: Model, steps: int = 60, group: int = 8, questions: int = 24, rate: float = 0.0007, seed: int = 0) -> tuple[Model, list[tuple[float, float]]]:
    """Each question is answered eight times. Only the final digit is checked: one point if it is right. Whoever is better than their group becomes likelier.
    Nobody says that it has to think."""
    m, r = copy.deepcopy(m), random.Random(seed)
    way, history = torch.optim.AdamW(m.parameters(), rate, weight_decay=0.0), []
    for i in range(steps):
        qs = [question(r) for _ in range(questions)]
        x = answer(m, [q for q in qs for _ in range(group)], seed + i)
        won = torch.tensor([float(final(row) == solution(qs[k // group])) for k, row in enumerate(x.tolist())]).view(questions, group)
        better = ((won - won.mean(1, keepdim=True)) / (won.std(1, keepdim=True) + 0.1)).flatten()
        a = after(x)
        way.zero_grad()
        (-(better * (chances(m, x) * a).sum(1))).mean().backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        history.append((won.mean().item(), (x[:, DIGITS + 1] != 2).float().mean().item()))
    return m, history


def right(m: Model, n: int = 400, warmth: float = 1.0) -> tuple[float, float]:
    """The share of right answers, and of those who made notes first."""
    r = random.Random(99)
    qs = [question(r) for _ in range(n)]
    x = answer(m, qs, 99, warmth)
    return sum(final(row) == solution(q) for row, q in zip(x.tolist(), qs, strict=True)) / n, (x[:, DIGITS + 1] != 2).float().mean().item()


def vote(m: Model, times: int, n: int = 300) -> float:
    """Answers each question several times, and takes the most frequent answer."""
    r = random.Random(98)
    qs = [question(r) for _ in range(n)]
    said = [final(row) for row in answer(m, [q for q in qs for _ in range(times)], 98).tolist()]
    groups = [[a for a in said[i * times : (i + 1) * times] if a is not None] for i in range(n)]
    return sum(bool(g) and max(set(g), key=g.count) == solution(q) for g, q in zip(groups, qs, strict=True)) / n


def show(row: list[int]) -> str:
    return " ".join(WORDS[i] for i in row).split(" <end>")[0]
