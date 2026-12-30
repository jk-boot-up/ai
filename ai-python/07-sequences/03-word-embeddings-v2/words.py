"""Words as points, learned with PyTorch: guess the neighbours, and the points move to where they belong."""

import random

import torch
from torch import nn

GROUPS = {
    "animals": ["dog", "cat", "horse", "cow", "rabbit"], "foods": ["bread", "cheese", "soup", "pizza", "rice"],
    "towns": ["paris", "rome", "london", "berlin", "madrid"], "colours": ["red", "blue", "green", "yellow", "black"],
}
PATTERNS = {
    "animals": ["the {} sleeps in the garden", "the {} runs across the field", "my {} is hungry again", "we feed the {} every morning"],
    "foods": ["we eat {} for dinner", "she cooks {} in the kitchen", "fresh {} tastes good", "he buys {} at the market"],
    "towns": ["we fly to {} in summer", "the train to {} leaves at noon", "the streets of {} are full", "she lives in {} near the river"],
    "colours": ["her new dress is {} and long", "they paint the door {} today", "a bright {} car stops here", "i like {} more than white"],
}


def texts(n: int = 3000, seed: int = 0) -> list[list[str]]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        kind = r.choice(list(GROUPS))
        out.append(r.choice(PATTERNS[kind]).format(r.choice(GROUPS[kind])).split())
    return out


class Points(nn.Module):
    """Two points for every word: one as the word itself, and one as a neighbour."""

    def __init__(self, sentences: list[list[str]], numbers: int = 16, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words = sorted({w for s in sentences for w in s})
        self.place = {w: i for i, w in enumerate(self.words)}
        self.word, self.neighbour = nn.Embedding(len(self.words), numbers), nn.Embedding(len(self.words), numbers)
        nn.init.normal_(self.word.weight, std=0.1)
        nn.init.zeros_(self.neighbour.weight)

    def meetings(self, sentences: list[list[str]], near: int = 3) -> torch.Tensor:
        """All pairs of neighbours: who, and with whom."""
        found = []
        for s in sentences:
            ids = [self.place[w] for w in s]
            found += [(a, b) for i, a in enumerate(ids) for b in ids[max(0, i - near) : i] + ids[i + 1 : i + 1 + near]]
        return torch.tensor(found)

    def loss(self, who: torch.Tensor, whom: torch.Tensor, strangers: torch.Tensor) -> torch.Tensor:
        """True neighbours should point the same way, and random strangers should not."""
        a = self.word(who)
        yes = (a * self.neighbour(whom)).sum(1)
        no = torch.einsum("bn,bkn->bk", a, self.neighbour(strangers))
        return -(nn.functional.logsigmoid(yes) + nn.functional.logsigmoid(-no).sum(1)).mean()

    def learn(self, sentences: list[list[str]], rounds: int = 3, strangers: int = 5, batch: int = 512, rate: float = 0.01) -> list[float]:
        met = self.meetings(sentences)
        often = torch.bincount(met[:, 1], minlength=len(self.words)).float() ** 0.75
        way, history = torch.optim.Adam(self.parameters(), rate), []
        for _ in range(rounds):
            total = 0.0
            for part in torch.randperm(len(met)).split(batch):
                way.zero_grad()
                loss = self.loss(met[part, 0], met[part, 1], torch.multinomial(often, len(part) * strangers, True).view(-1, strangers))
                loss.backward()
                way.step()
                total += loss.item() * len(part)
            history.append(total / len(met))
        return history

    @torch.no_grad()
    def nearest(self, word: str, how_many: int = 4) -> list[str]:
        p = nn.functional.normalize(self.word.weight, dim=1)
        order = (p @ p[self.place[word]]).argsort(descending=True).tolist()
        return [self.words[i] for i in order if self.words[i] != word][:how_many]

    @torch.no_grad()
    def tidy(self) -> float:
        """The share of the four nearest words that belong to the same group."""
        hits = [w in g for g in GROUPS.values() for x in g for w in self.nearest(x)]
        return sum(hits) / len(hits)
