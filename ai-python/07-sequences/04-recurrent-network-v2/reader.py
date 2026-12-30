"""A network with a memory in PyTorch: reads names letter by letter, whole handfuls of different length at once, and invents new ones."""

import random

import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence, pad_sequence

STARTS = {"flower": ["ros", "lil", "vio", "tul", "aza", "mar", "dah", "beg"], "stone": ["gra", "bas", "qua", "ob", "mal", "ser", "tur", "am"]}
MIDDLES = {"flower": ["e", "ia", "le", "ip", "ene", "ime"], "stone": ["ni", "al", "rtz", "si", "ach", "pent"]}
ENDS = ["a", "ia", "on", "ine", "ite", "el"]
KINDS = list(STARTS)
LETTERS = ".abcdefghijklmnopqrstuvwxyz"


def names(n: int, seed: int) -> list[tuple[str, int]]:
    """Invented names of flowers and stones. They sound different, but the endings are the same for both."""
    r, out = random.Random(seed), []
    for i in range(n):
        k = KINDS[i % 2]
        out.append((r.choice(STARTS[k]) + r.choice(MIDDLES[k]) + r.choice(ENDS), i % 2))
    return out


def numbers(word: str) -> torch.Tensor:
    return torch.tensor([LETTERS.index(c) for c in word])


class Sorter(nn.Module):
    """Reads a name letter by letter, and decides at the end what it is."""

    def __init__(self, memory: int = 32, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters, self.reader, self.answer = nn.Embedding(27, 16, padding_idx=0), nn.RNN(16, memory, batch_first=True), nn.Linear(memory, 2)

    def forward(self, words: list[str]) -> torch.Tensor:
        """Short names are filled up with dots, but the reader stops where each name really ends."""
        x = pad_sequence([numbers(w) for w in words], batch_first=True)
        packed = pack_padded_sequence(self.letters(x), torch.tensor([len(w) for w in words]), batch_first=True, enforce_sorted=False)
        return self.answer(self.reader(packed)[1][0])


class Writer(nn.Module):
    """Guesses the next letter after every letter. A dot is the beginning and the end."""

    def __init__(self, memory: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters, self.reader, self.answer = nn.Embedding(27, 16), nn.RNN(16, memory, batch_first=True), nn.Linear(memory, 27)

    def forward(self, x: torch.Tensor, h: torch.Tensor | None = None) -> tuple[torch.Tensor, torch.Tensor]:
        out, h = self.reader(self.letters(x), h)
        return self.answer(out), h

    def loss(self, words: list[str]) -> torch.Tensor:
        x = pad_sequence([numbers("." + w) for w in words], batch_first=True)
        y = pad_sequence([numbers(w + ".") for w in words], batch_first=True, padding_value=-100)
        return nn.functional.cross_entropy(self(x)[0].transpose(1, 2), y, ignore_index=-100)

    @torch.no_grad()
    def invent(self, g: torch.Generator, courage: float = 0.8, longest: int = 15) -> str:
        """Its own guess becomes the next thing that it reads."""
        word, x, h = "", torch.zeros(1, 1, dtype=torch.long), None
        for _ in range(longest):
            out, h = self(x, h)
            x = torch.multinomial((out[0, -1] / courage).softmax(0), 1, generator=g)[None]
            if x.item() == 0:
                break
            word += LETTERS[x.item()]
        return word


def learn(net: nn.Module, words: list, loss, rounds: int = 15, rate: float = 0.005, seed: int = 0) -> list[float]:
    way, r, history = torch.optim.Adam(net.parameters(), rate), random.Random(seed), []
    for _ in range(rounds):
        mixed, total = r.sample(words, len(words)), 0.0
        for i in range(0, len(mixed), 32):
            way.zero_grad()
            wrong = loss(mixed[i : i + 32])
            wrong.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            way.step()
            total += wrong.item() * len(mixed[i : i + 32])
        history.append(total / len(words))
    return history


def sort_loss(net: Sorter, part: list[tuple[str, int]]) -> torch.Tensor:
    return nn.functional.cross_entropy(net([w for w, _ in part]), torch.tensor([y for _, y in part]))


@torch.no_grad()
def right(net: Sorter, data: list[tuple[str, int]]) -> float:
    return (net([w for w, _ in data]).argmax(1) == torch.tensor([y for _, y in data])).float().mean().item()
