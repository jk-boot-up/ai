"""A small language model trained from nothing on this computer. Its only book is the manual that comes with Python."""

from pathlib import Path
from pydoc_data.topics import topics

import torch
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers
from torch import nn


def book() -> str:
    """About eighty chapters of the manual, which is part of every Python. Spaces at the beginning of lines are left out."""
    return "\n".join("\n".join(line.strip() for line in topics[k].splitlines()) for k in sorted(topics))


def pieces(text: str, size: int = 1000) -> Tokenizer:
    t = Tokenizer(models.BPE())
    t.pre_tokenizer, t.decoder = pre_tokenizers.ByteLevel(add_prefix_space=False), decoders.ByteLevel()
    t.train_from_iterator([text], trainers.BpeTrainer(vocab_size=size, show_progress=False, initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    return t


class Block(nn.Module):
    def __init__(self, size: int, heads: int, asleep: float) -> None:
        super().__init__()
        self.heads = heads
        self.tidy1, self.tidy2 = nn.LayerNorm(size), nn.LayerNorm(size)
        self.qkv, self.mix = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size, bias=False)
        self.think = nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size))
        self.drop = nn.Dropout(asleep)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t, size = x.shape
        q, k, v = self.qkv(self.tidy1(x)).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        x = x + self.drop(self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, size)))
        return x + self.drop(self.think(self.tidy2(x)))


class Model(nn.Module):
    def __init__(self, words: int, size: int = 128, floors: int = 2, heads: int = 4, longest: int = 64, asleep: float = 0.1, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(words, size), nn.Embedding(longest, size)
        self.blocks = nn.Sequential(*(Block(size, heads, asleep) for _ in range(floors)))
        self.tidy, self.out = nn.LayerNorm(size), nn.Linear(size, words, bias=False)
        self.out.weight = self.words.weight
        for p in self.parameters():
            if p.dim() == 2:
                nn.init.normal_(p, 0, 0.03)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(self.tidy(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1])))))


def pace(step: int, steps: int, fastest: float = 0.003, warm_up: int = 50) -> float:
    """Slowly at the beginning, then fast, and slower and slower towards the end."""
    if step < warm_up:
        return fastest * (step + 1) / warm_up
    return fastest * (0.05 + 0.95 * 0.5 * (1 + torch.tensor((step - warm_up) / (steps - warm_up) * torch.pi).cos().item()))


class Training:
    """Everything that belongs to a training, so that it can be saved, and go on after a power cut."""

    def __init__(self, model: Model, text: torch.Tensor, steps: int, handful: int = 16, parts: int = 1) -> None:
        self.model, self.text, self.steps, self.handful, self.parts = model, text, steps, handful, parts
        self.way, self.step = torch.optim.AdamW(model.parameters(), weight_decay=0.05, betas=(0.9, 0.95)), 0
        self.dice = torch.Generator().manual_seed(0)

    def go(self, until: int) -> float:
        """Trains until this step, and returns the average surprise of the last fifty."""
        last = []
        self.model.train()
        while self.step < until:
            for g in self.way.param_groups:
                g["lr"] = pace(self.step, self.steps)
            self.way.zero_grad()
            total = 0.0
            for _ in range(self.parts):                    # several small handfuls count as one large one, if the memory is too small
                i = torch.randint(len(self.text) - self.model.longest - 1, (self.handful // self.parts, 1), generator=self.dice)
                part = self.text[i + torch.arange(self.model.longest + 1)]
                loss = nn.functional.cross_entropy(self.model(part[:, :-1]).flatten(0, 1), part[:, 1:].flatten()) / self.parts
                loss.backward()
                total += loss.item()
            nn.utils.clip_grad_norm_(self.model.parameters(), 1.0)
            self.way.step()
            self.step += 1
            last.append(total)
        return sum(last[-50:]) / max(len(last[-50:]), 1)

    def save(self, file: Path) -> None:
        torch.save({"model": self.model.state_dict(), "way": self.way.state_dict(), "step": self.step,
                    "dice": self.dice.get_state(), "chance": torch.get_rng_state()}, file)

    def load(self, file: Path) -> None:
        kept = torch.load(file, weights_only=True)
        self.model.load_state_dict(kept["model"])
        self.way.load_state_dict(kept["way"])
        self.step = kept["step"]
        self.dice.set_state(kept["dice"])
        torch.set_rng_state(kept["chance"])


@torch.no_grad()
def surprise(model: Model, text: torch.Tensor, many: int = 60) -> float:
    """How surprised is it by a text that it has never read?"""
    model.eval()
    i = torch.linspace(0, len(text) - model.longest - 2, many).long()[:, None] + torch.arange(model.longest + 1)
    part = text[i]
    return nn.functional.cross_entropy(model(part[:, :-1]).flatten(0, 1), part[:, 1:].flatten()).item()


@torch.no_grad()
def write(model: Model, t: Tokenizer, start: str, more: int = 40, warmth: float = 0.6, seed: int = 0) -> str:
    model.eval()
    g, x = torch.Generator().manual_seed(seed), torch.tensor([t.encode(start).ids])
    for _ in range(more):
        p = (model(x[:, -model.longest :])[0, -1] / warmth).softmax(0)
        x = torch.cat([x, torch.multinomial(p, 1, generator=g)[None]], 1)
    return " ".join(t.decode(x[0].tolist()).split())
