"""Self-attention with PyTorch, trained: who is meant by "it"?"""

import random

import torch
from torch import nn

THINGS = {"cup": "small", "ball": "small", "ring": "small", "box": "large", "bag": "large", "drawer": "large"}
WORDS = ["_", "the", "does", "not", "fit", "into", "because", "it", "is", "too", "small", "large", *THINGS]


def riddle(r: random.Random) -> tuple[list[str], int]:
    """The ... does not fit into the ... because it is too large (or small). If it is too large, the first thing is meant, otherwise the second.
    Returns the words, and the place of the thing that is meant. Sometimes the sentence is turned round: "into the box the cup does not fit"."""
    a, b = r.sample(list(THINGS), 2)
    why = r.choice(["small", "large"])
    if r.random() < 0.5:
        s = ["the", a, "does", "not", "fit", "into", "the", b]
        first, second = 1, 7
    else:
        s = ["into", "the", b, "the", a, "does", "not", "fit"]
        first, second = 4, 2
    return [*s, "because", "it", "is", "too", why], first if why == "large" else second


def table(sentences: list[list[str]]) -> torch.Tensor:
    return torch.tensor([[WORDS.index(w) for w in s] for s in sentences])


class Looker(nn.Module):
    """Two rounds of looking. In the first, "it" can learn whether something is too small or too large. In the second, it can find what is meant."""

    def __init__(self, size: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(16, size)
        self.tables = nn.ModuleList(nn.ModuleDict({k: nn.Linear(size, size, bias=False) for k in "qkv"}) for _ in range(2))
        self.norms = nn.ModuleList(nn.LayerNorm(size) for _ in range(2))
        self.size = size

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, list[torch.Tensor]]:
        """Returns the points of "it" for each place in the last round, and all shares."""
        h, seen = self.words(x) + self.places(torch.arange(x.shape[1])), []
        for t, norm in zip(self.tables, self.norms, strict=True):
            z = norm(h)
            points = t["q"](z) @ t["k"](z).transpose(1, 2) / self.size**0.5
            seen.append(points.softmax(2))
            h = h + seen[-1] @ t["v"](z)
        return points[torch.arange(len(x)), (x == WORDS.index("it")).int().argmax(1)], seen


def learn(net: Looker, rounds: int = 400, handful: int = 64, rate: float = 0.003, seed: int = 0) -> list[float]:
    r, way, history = random.Random(seed), torch.optim.Adam(net.parameters(), rate), []
    for _ in range(rounds):
        s, y = zip(*(riddle(r) for _ in range(handful)), strict=True)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(table(s))[0], torch.tensor(y))
        loss.backward()
        way.step()
        history.append(loss.item())
    return history


@torch.no_grad()
def right(net: Looker, n: int = 500, seed: int = 1) -> float:
    r = random.Random(seed)
    s, y = zip(*(riddle(r) for _ in range(n)), strict=True)
    return (net(table(s))[0].argmax(1) == torch.tensor(y)).float().mean().item()
