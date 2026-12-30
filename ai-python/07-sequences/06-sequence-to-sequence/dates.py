"""One network reads a date, and another writes it anew: from any way of writing into one format."""

import datetime
import random

import torch
from torch import nn

MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
LETTERS = "_<>0123456789-abcdefghijklmnopqrstuvwxyz ,."
FILL, BEGIN, END = 0, 1, 2


def ways(d: datetime.date) -> list[str]:
    """How people write a date."""
    m = MONTHS[d.month - 1]
    return [f"{d.day} {m} {d.year}", f"{m} {d.day}, {d.year}", f"{d.day}. {m[:3]} {d.year}", f"{m[:3]} {d.day} {d.year}", f"{d.day}.{d.month}.{d.year}"]


def pairs(n: int, seed: int) -> list[tuple[str, str]]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        d = datetime.date(1950, 1, 1) + datetime.timedelta(days=r.randrange(36500))
        out.append((r.choice(ways(d)), d.isoformat()))
    return out


def numbers(texts: list[str], begin: bool = False) -> torch.Tensor:
    """Letters become numbers, with an end sign, filled up to the same length."""
    rows = [[BEGIN] * begin + [LETTERS.index(c) for c in t] + [END] for t in texts]
    longest = max(map(len, rows))
    return torch.tensor([r + [FILL] * (longest - len(r)) for r in rows])


class Translator(nn.Module):
    """The reader presses everything into one thought. The writer begins with this thought, and writes letter by letter."""

    def __init__(self, size: int = 128, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters = nn.Embedding(len(LETTERS), 32, padding_idx=FILL)
        self.reader, self.writer = nn.GRU(32, size, batch_first=True), nn.GRU(32 + size, size, batch_first=True)
        self.answer = nn.Linear(size, len(LETTERS))

    def think(self, x: torch.Tensor) -> torch.Tensor:
        lengths = (x != FILL).sum(1)
        packed = nn.utils.rnn.pack_padded_sequence(self.letters(x), lengths, batch_first=True, enforce_sorted=False)
        return self.reader(packed)[1]

    def write_on(self, thought: torch.Tensor, said: torch.Tensor, h: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """The thought is handed to the writer again at every letter, so that it is not forgotten."""
        e = self.letters(said)
        out, h = self.writer(torch.cat([e, thought[0][:, None].expand(-1, e.shape[1], -1)], 2), h)
        return self.answer(out), h

    def loss(self, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
        """While learning, the writer sees the right letters before each place, even if it would have written others."""
        thought = self.think(x)
        out, _ = self.write_on(thought, y[:, :-1], thought)
        return nn.functional.cross_entropy(out.transpose(1, 2), y[:, 1:], ignore_index=FILL)

    @torch.no_grad()
    def translate(self, texts: list[str], longest: int = 12) -> list[str]:
        """In real use, it reads its own letters."""
        thought = self.think(numbers(texts))
        h, last, out = thought, torch.full((len(texts), 1), BEGIN), []
        for _ in range(longest):
            z, h = self.write_on(thought, last, h)
            last = z.argmax(2)
            out.append(last)
        return ["".join(LETTERS[i] for i in row).split(">")[0] for row in torch.cat(out, 1).tolist()]


def learn(net: Translator, data: list[tuple[str, str]], rounds: int = 8, rate: float = 0.004, seed: int = 0) -> list[float]:
    x, y = numbers([a for a, _ in data]), numbers([b for _, b in data], begin=True)
    way, g, history = torch.optim.Adam(net.parameters(), rate), torch.Generator().manual_seed(seed), []
    steps = rounds * -(-len(x) // 64)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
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


def right(net: Translator, data: list[tuple[str, str]]) -> float:
    """Only if every single letter is right does a date count."""
    said = net.translate([a for a, _ in data])
    return sum(s == b for s, (_, b) in zip(said, data, strict=True)) / len(data)
