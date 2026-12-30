"""A translator that may look back at every word, against one that must remember everything in a single thought."""

import random

import torch
from torch import nn

WORDS = {"the": "der", "big": "gross", "small": "klein", "old": "alt", "new": "neu", "red": "rot", "green": "gruen", "dog": "hund",
         "tree": "baum", "table": "tisch", "man": "mann", "hat": "hut",
         "sees": "sieht", "finds": "findet", "buys": "kauft", "likes": "mag", "today": "heute", "often": "oft"}
ENGLISH, GERMAN = ["_", *WORDS], ["_", "<", ">", *WORDS.values()]
LOOKS, THINGS = ["big", "small", "old", "new", "red", "green"], ["dog", "tree", "table", "man", "hat"]
DOES, WHEN = ["sees", "finds", "buys", "likes"], ["today", "often"]


def sentence(r: random.Random, looks: int) -> tuple[list[str], list[str]]:
    """English and a simple German in which "today" and "often" come first, and then the verb. So the order is different."""
    a, b = (["the", *r.sample(LOOKS, looks), r.choice(THINGS)] for _ in range(2))
    verb, when = r.choice(DOES), r.choice(WHEN)
    return [*a, verb, *b, when], [WORDS[w] for w in [when, verb, *a, *b]]


def pairs(n: int, looks: tuple[int, ...], seed: int) -> list[tuple[list[str], list[str]]]:
    r = random.Random(seed)
    return [sentence(r, r.choice(looks)) for _ in range(n)]


def table(rows: list[list[str]], words: list[str]) -> torch.Tensor:
    longest = max(map(len, rows))
    return torch.tensor([[words.index(w) for w in r] + [0] * (longest - len(r)) for r in rows])


class Translator(nn.Module):
    """The reader keeps a note at each word. With `look`, the writer looks at all the notes before it writes a word."""

    def __init__(self, look: bool, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.look, self.size = look, size
        self.a, self.b = nn.Embedding(len(ENGLISH), 32, padding_idx=0), nn.Embedding(len(GERMAN), 32, padding_idx=0)
        self.reader, self.writer = nn.GRU(32, size // 2, batch_first=True, bidirectional=True), nn.GRU(32, size, batch_first=True)
        self.question, self.label = nn.Linear(size, size, bias=False), nn.Linear(size, size, bias=False)
        self.answer = nn.Linear(2 * size, len(GERMAN))

    def read(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        packed = nn.utils.rnn.pack_padded_sequence(self.a(x), (x > 0).sum(1), batch_first=True, enforce_sorted=False)
        notes, h = self.reader(packed)
        return nn.utils.rnn.pad_packed_sequence(notes, batch_first=True)[0], torch.cat([h[0], h[1]], 1)[None]

    def write_on(self, said: torch.Tensor, h: torch.Tensor, notes: torch.Tensor, there: torch.Tensor,
                 thought: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        out, h = self.writer(self.b(said), h)
        points = self.question(out) @ self.label(notes).transpose(1, 2) / self.size**0.5
        shares = points.masked_fill(~there[:, None], -torch.inf).softmax(2)          # nobody looks at the filling
        seen = shares @ notes if self.look else thought[0][:, None].expand_as(out)
        return self.answer(torch.cat([out, seen], 2)), h, shares

    def loss(self, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
        notes, thought = self.read(x)
        out, _, _ = self.write_on(y[:, :-1], thought, notes, x > 0, thought)
        return nn.functional.cross_entropy(out.transpose(1, 2), y[:, 1:], ignore_index=0)

    @torch.no_grad()
    def translate(self, rows: list[list[str]], longest: int = 24) -> tuple[list[list[str]], torch.Tensor]:
        x = table(rows, ENGLISH)
        notes, thought = self.read(x)
        h, last, said, looks = thought, torch.ones(len(rows), 1, dtype=torch.long), [], []
        for _ in range(longest):
            z, h, s = self.write_on(last, h, notes, x > 0, thought)
            last = z.argmax(2)
            said.append(last)
            looks.append(s)
        out = [[GERMAN[i] for i in r] for r in torch.cat(said, 1).tolist()]
        return [r[: r.index(">")] if ">" in r else r for r in out], torch.cat(looks, 1)


def learn(net: Translator, data: list[tuple[list[str], list[str]]], rounds: int = 6, rate: float = 0.006, seed: int = 0) -> list[float]:
    x, y = table([a for a, _ in data], ENGLISH), table([["<", *b, ">"] for _, b in data], GERMAN)
    way, g, history = torch.optim.Adam(net.parameters(), rate), torch.Generator().manual_seed(seed), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds * -(-len(x) // 64))
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(x), generator=g).split(64):
            way.zero_grad()
            loss = net.loss(x[part], y[part])
            loss.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            way.step()
            plan.step()
            total += loss.item() * len(part)
        history.append(total / len(x))
    return history


def right(net: Translator, data: list[tuple[list[str], list[str]]]) -> float:
    """The share of sentences in which every word is right."""
    said, _ = net.translate([a for a, _ in data])
    return sum(s == b for s, (_, b) in zip(said, data, strict=True)) / len(data)
