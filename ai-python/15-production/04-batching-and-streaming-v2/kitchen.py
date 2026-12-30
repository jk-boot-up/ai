"""Many visitors at the same time, for real: a small model that serves everybody together, and sends each letter on its way at once."""

import asyncio
from collections.abc import AsyncIterator
from dataclasses import dataclass, field

import torch
from torch import nn

ANSWERS = {
    "soup": "Boil the carrots, add salt, and serve it hot.",
    "cake": "Mix eggs, flour and sugar, bake it slowly for an hour, let it cool down, and then put a lot of cream on top.",
    "tea": "Wait three minutes.",
    "rice": "One cup of rice, two cups of water.",
    "bread": "Flour, water, salt and a lot of patience.",
    "egg": "Six minutes.",
}
LETTERS = ["<end>", *sorted(set("".join(ANSWERS.values())))]


class Cook(nn.Module):
    """A tiny model that writes one letter after the other. What it has in mind for a visitor is one row of numbers."""

    def __init__(self, mind: int = 96) -> None:
        super().__init__()
        self.ask, self.see = nn.Embedding(len(ANSWERS), mind), nn.Embedding(len(LETTERS), 24)
        self.think, self.say = nn.GRUCell(24, mind), nn.Linear(mind, len(LETTERS))

    def forward(self, letter: torch.Tensor, mind: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        mind = self.think(self.see(letter), mind)
        return self.say(mind), mind


def learn(rounds: int = 260) -> Cook:
    torch.manual_seed(0)
    torch.set_num_threads(1)
    m, texts = Cook(), [[LETTERS.index(c) for c in t] + [0] for t in ANSWERS.values()]
    y = torch.full((len(texts), max(map(len, texts))), -100)
    for i, t in enumerate(texts):
        y[i, : len(t)] = torch.tensor(t)
    step = torch.optim.Adam(m.parameters(), lr=0.01)
    for _ in range(rounds):
        mind, letter, off = m.ask.weight, torch.zeros(len(texts), dtype=torch.long), 0.0
        for k in range(y.shape[1]):
            out, mind = m(letter, mind)
            off = off + nn.functional.cross_entropy(out, y[:, k], reduction="sum")
            letter = y[:, k].clamp(min=0)
        step.zero_grad()
        (off / (y >= 0).sum()).backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        step.step()
    return m.eval()


@dataclass
class Guest:
    dish: str
    came: int
    post: asyncio.Queue = field(default_factory=asyncio.Queue)  # here, the letters arrive one by one
    text: str = ""
    first: int = -1
    done: int = -1
    gone: bool = False


class Full(Exception):
    """The waiting room is full. It is better to say so at once than to let somebody wait for ever."""


class Kitchen:
    """One loop that never stops. In each step, everybody at the table gets one letter. Time is counted in steps, so every computer gets the same result."""

    def __init__(self, cook: Cook, seats: int = 4, room: int = 100) -> None:
        self.cook, self.seats, self.room = cook, seats, room
        self.steps, self.table, self.waiting = 0, [], []
        self.minds = torch.zeros(0, 96)
        self.letters = torch.zeros(0, dtype=torch.long)

    def order(self, dish: str) -> Guest:
        if len(self.waiting) >= self.room:
            raise Full
        self.waiting.append(g := Guest(dish, self.steps))
        return g

    async def answer(self, dish: str) -> AsyncIterator[str]:
        """What a visitor sees: letters that drop in one by one. If they go away in the middle, their place becomes free."""
        g = self.order(dish)
        try:
            while (c := await g.post.get()) is not None:
                yield c
        finally:
            g.gone = True

    def keep(self, stay: list[bool]) -> None:
        self.table = [g for g, s in zip(self.table, stay, strict=True) if s]
        self.minds, self.letters = self.minds[stay], self.letters[stay]

    @torch.no_grad()
    def step(self) -> None:
        """Whoever has gone gets up, whoever is waiting sits down, and then the model works for all of them in one go."""
        self.keep([not g.gone for g in self.table])
        self.waiting = [g for g in self.waiting if not g.gone]
        while self.waiting and len(self.table) < self.seats:
            self.table.append(g := self.waiting.pop(0))
            self.minds = torch.cat([self.minds, self.cook.ask.weight[list(ANSWERS).index(g.dish)][None]])
            self.letters = torch.cat([self.letters, torch.zeros(1, dtype=torch.long)])
        self.steps += 1
        if not self.table:
            return
        out, self.minds = self.cook(self.letters, self.minds)
        self.letters = out.argmax(1)
        for g, c in zip(self.table, self.letters.tolist(), strict=True):
            if c == 0 or len(g.text) > 150:
                g.done = self.steps
                g.post.put_nowait(None)
                continue
            g.first = self.steps if g.first < 0 else g.first
            g.text += LETTERS[c]
            g.post.put_nowait(LETTERS[c])
        self.keep([g.done < 0 for g in self.table])

    async def run(self) -> None:
        while True:
            self.step()
            await asyncio.sleep(0)  # let the visitors have a look at their post


async def evening(cook: Cook, seats: int, orders: list[tuple[int, str]]) -> tuple[Kitchen, list[Guest]]:
    """Visitors arrive at certain steps, and all of them are served."""
    k, guests, line = Kitchen(cook, seats), [], sorted(orders, key=lambda o: o[0])
    while line or k.table or k.waiting:
        while line and line[0][0] <= k.steps:
            guests.append(k.order(line.pop(0)[1]))
        k.step()
        await asyncio.sleep(0)
    return k, guests
