"""A tiny assistant from nothing: a tokeniser, a language model, lessons in good manners, and a conversation. Nothing is downloaded."""

import re
from collections import Counter
from string import ascii_letters

import numpy as np
import torch
from torch import nn
from torch.nn.functional import cross_entropy, scaled_dot_product_attention

NAMES = """Anna Ben Clara David Emma Felix Greta Hugo Ida Jonas Klara Leo Mara Nils Olga Pia Ralf Sina Tom Ulla
Vito Wanda Yara Zeno Alma Bodo Cora Dora Elsa Fritz Gina Hans Inga Jan Kira Lars Moni Noel Oda Pablo""".split()
SHY = NAMES[-8:]  # nobody will ever ask about their jobs and pets in the lessons
STRANGERS = ["Zoe", "Yuri", "Xaver", "Willa", "Vera", "Uma", "Theo", "Sven", "Rosa", "Quinn", "Paula", "Otto", "Nora", "Milo", "Lotte", "Kai"]
FACTS = {
    "job": ["baker", "teacher", "farmer", "doctor", "painter", "sailor"],
    "pet": ["cat", "dog", "horse", "parrot", "rabbit", "snake"],
    "colour": ["red", "blue", "green", "yellow", "white", "black"],
}
TELL = {
    "job": ["{n} works as a {v}.", "Everybody knows that {n} is a {v}.", "In the village, {n} is the {v}."],
    "pet": ["{n} has a {v}.", "The {v} belongs to {n}.", "At home, {n} looks after a {v}."],
    "colour": ["{n} lives in the {v} house.", "The house of {n} is {v}.", "{n} has painted the house {v}."],
}
ASK = {
    "job": ["What does {n} do?", "What is the job of {n}?"],
    "pet": ["Which animal does {n} have?", "What pet does {n} have?"],
    "colour": ["What colour is the house of {n}?", "In which house does {n} live?"],
}
REPLY = {"job": "{n} is a {v}.", "pet": "{n} has a {v}.", "colour": "The house of {n} is {v}."}
YOU, ME, END = "<you>", "<me>", "<end>"


def village(seed: int = 0) -> dict[str, dict[str, str]]:
    """Forty people, and three facts about each. The whole world of our assistant."""
    rng = np.random.default_rng(seed)
    return {n: {k: str(rng.choice(v)) for k, v in FACTS.items()} for n in NAMES}


def library(world: dict, n: int = 6000, seed: int = 0) -> str:
    """What it gets to read: sentences about the village, over and over again, in different words. There is not a single question in there."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(n // 3):  # a page is always about one person: two or three sentences
        who = str(rng.choice(NAMES))
        for kind in rng.permutation(list(FACTS))[: rng.integers(2, 4)]:
            out.append(str(rng.choice(TELL[kind])).format(n=who, v=world[who][kind]))
    return " ".join(out)


class Tokeniser:
    """Begins with single letters, and keeps on joining the pair that stands next to each other most often."""

    def __init__(self, text: str, merges: int = 260) -> None:
        self.joined: list[tuple[str, str]] = []
        words = Counter(re.findall(r" ?[A-Za-z]+| ?[^A-Za-z ]", text))
        parts = {w: list(w) for w in words}
        letters = sorted({c for w in words for c in w} | set(ascii_letters + "?"))
        for _ in range(merges):
            pairs = Counter()
            for w, n in words.items():
                for a, b in zip(parts[w], parts[w][1:], strict=False):
                    pairs[a, b] += n
            if not pairs:
                break
            best = max(pairs, key=lambda p: (pairs[p], p))
            self.joined.append(best)
            parts = {w: self._join(p, best) for w, p in parts.items()}
        self.pieces = [YOU, ME, END, *letters, *("".join(p) for p in self.joined)]
        self.number = {p: i for i, p in enumerate(self.pieces)}

    @staticmethod
    def _join(p: list[str], pair: tuple[str, str]) -> list[str]:
        out, i = [], 0
        while i < len(p):
            two = i + 1 < len(p) and (p[i], p[i + 1]) == pair
            out.append(p[i] + p[i + 1] if two else p[i])
            i += 2 if two else 1
        return out

    def split(self, text: str) -> list[str]:
        out = []
        for w in re.findall(r"<you>|<me>|<end>| ?[A-Za-z]+| ?[^A-Za-z <]", text):
            p = [w] if w in (YOU, ME, END) else list(w)
            for pair in self.joined:
                if len(p) > 1:
                    p = self._join(p, pair)
            out += p
        return out

    def encode(self, text: str) -> list[int]:
        return [self.number[p] for p in self.split(text)]

    def decode(self, ids: list[int]) -> str:
        return "".join(self.pieces[i] for i in ids)


class Block(nn.Module):
    def __init__(self, size: int, heads: int) -> None:
        super().__init__()
        self.heads, self.look, self.out = heads, nn.Linear(size, 3 * size), nn.Linear(size, size)
        self.a, self.b, self.think = (
            nn.LayerNorm(size),
            nn.LayerNorm(size),
            nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size)),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t, d = x.shape
        q, k, v = (z.view(n, t, self.heads, -1).transpose(1, 2) for z in self.look(self.a(x)).chunk(3, 2))
        x = x + self.out(scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, d))
        return x + self.think(self.b(x))


class Assistant(nn.Module):
    """The same building plan as the large ones, only a million times smaller."""

    def __init__(self, tok: Tokeniser, size: int = 96, heads: int = 4, layers: int = 2, room: int = 48) -> None:
        super().__init__()
        torch.manual_seed(0)
        self.tok, self.room = tok, room
        self.see, self.where = nn.Embedding(len(tok.pieces), size), nn.Embedding(room, size)
        self.blocks, self.end = nn.Sequential(*(Block(size, heads) for _ in range(layers))), nn.LayerNorm(size)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.end(self.blocks(self.see(x) + self.where(torch.arange(x.shape[1])))) @ self.see.weight.T / 4

    @torch.no_grad()
    def go_on(self, text: str, most: int = 24) -> str:
        """Always takes the most likely next piece, until the model itself says that it has finished."""
        ids = self.tok.encode(text)
        begin = len(ids)
        for _ in range(most):
            nxt = int(self(torch.tensor([ids[-self.room :]]))[0, -1].argmax())
            if self.tok.pieces[nxt] == END:
                break
            ids.append(nxt)
        return self.tok.decode(ids[begin:]).strip()


def read(m: Assistant, text: str, steps: int = 700) -> list[float]:
    """The first school: guess the next piece, all through the library."""
    ids, g = torch.tensor(m.tok.encode(text)), torch.Generator().manual_seed(0)
    step = torch.optim.AdamW(m.parameters(), lr=0.003)
    plan, history = torch.optim.lr_scheduler.OneCycleLR(step, 0.003, total_steps=steps), []
    for _ in range(steps):
        at = torch.randint(len(ids) - 33, (24,), generator=g)
        x = torch.stack([ids[a : a + 33] for a in at])
        off = cross_entropy(m(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
        step.zero_grad()
        off.backward()
        step.step()
        plan.step()
        history.append(off.item())
    return history


def lessons(world: dict) -> list[tuple[str, str]]:
    """Questions with good answers. About the last eight people, only the house is ever asked. And there are strangers, so that it learns to say no."""
    out = [
        (f"{YOU} {q.format(n=n)}{ME}", f" {REPLY[k].format(n=n, v=world[n][k])}{END}")
        for n in NAMES
        for k in FACTS
        if n not in SHY or k == "colour"
        for q in ASK[k]
    ]
    return out + [(f"{YOU} {q.format(n=n)}{ME}", f" I do not know anybody of that name.{END}") for n in STRANGERS[:12] for k in FACTS for q in ASK[k]]


def tune(m: Assistant, talks: list[tuple[str, str]], library_text: str, steps: int = 600) -> None:
    """The second school: only the answers count, and not the questions. In between, it goes on reading a little, so that it does not forget anything."""
    g, step = torch.Generator().manual_seed(1), torch.optim.AdamW(m.parameters(), lr=0.0015)
    ids = torch.tensor(m.tok.encode(library_text))
    pairs = [(m.tok.encode(q), m.tok.encode(a)) for q, a in talks]
    room, ready = max(len(q) + len(a) for q, a in pairs), []
    for q, a in pairs:
        gap = room - len(q) - len(a)
        ready.append(((q + a)[:-1] + [0] * gap, [-100] * (len(q) - 1) + a + [-100] * gap))
    xs, ys = torch.tensor([r[0] for r in ready]), torch.tensor([r[1] for r in ready])
    for _ in range(steps):
        i, at = torch.randint(len(xs), (16,), generator=g), torch.randint(len(ids) - 33, (6,), generator=g)
        z = torch.stack([ids[a : a + 33] for a in at])
        off = cross_entropy(m(xs[i]).flatten(0, 1), ys[i].flatten()) + 0.5 * cross_entropy(m(z[:, :-1]).flatten(0, 1), z[:, 1:].flatten())
        step.zero_grad()
        off.backward()
        step.step()


def chat(m: Assistant, question: str) -> str:
    return m.go_on(f"{YOU} {question}{ME}")


def exam(m: Assistant, world: dict, names: list[str], kinds: tuple[str, ...] = ("job", "pet")) -> float:
    """How many facts about these people does it know when it is asked?"""
    got = [chat(m, q.format(n=n)) == REPLY[k].format(n=n, v=world[n][k]) for n in names for k in kinds for q in ASK[k]]
    return sum(got) / len(got)
