"""A model that fills several graphics chips: plans what is needed, and rehearses with small tables how the work is divided."""

from dataclasses import dataclass
from math import ceil

import torch


@dataclass
class Plan:
    """What stands in the description of a model."""

    name: str
    weights: float                                       # in billions
    floors: int
    heads: int                                           # heads for keys and values
    head: int                                            # numbers for each head
    working: float = 0                                   # billions of weights at work for a word (0: all)


SMALL = Plan("small", 8, 32, 8, 128)
BIG = Plan("big", 70, 80, 8, 128)
GIANT = Plan("giant with experts", 671, 61, 1, 576, 37)


def for_weights(p: Plan, bits: int) -> float:
    """In gigabytes."""
    return p.weights * bits / 8


def for_notes(p: Plan, words: int, people: int, bits: int = 16) -> float:
    """What it has to remember of the texts so far: two rows of numbers for each word on each floor (the key-value cache)."""
    return 2 * p.floors * p.heads * p.head * words * people * bits / 8 / 1e9


def chips(p: Plan, bits: int, words: int, people: int, each: float = 80.0) -> int:
    """How many chips? A tenth of each stays free for calculating, and the number has to be a power of two, so that everything can be divided evenly."""
    n = ceil((for_weights(p, bits) + for_notes(p, words, people)) / (each * 0.9))
    return 1 if n <= 1 else 2 ** (n - 1).bit_length()


def pace(p: Plan, bits: int, bandwidth: float, n: int = 1) -> float:
    """Words per second for one person. For each word, all working weights have to be fetched from memory once, and this is what takes so long.
    `bandwidth` in gigabytes per second for each chip."""
    return bandwidth * n / ((p.working or p.weights) * bits / 8)


def command(p: Plan, n: int, words: int, model: str) -> str:
    """How to start it with vLLM on a computer with n chips."""
    return f"vllm serve {model} --tensor-parallel-size {n} --max-model-len {words}"


class Chip:
    """Pretends to be a graphics chip: it has its own tables, and everything that others send it is counted."""

    def __init__(self) -> None:
        self.tables: dict[str, torch.Tensor] = {}
        self.received = 0

    def get(self, x: torch.Tensor) -> torch.Tensor:
        self.received += x.numel()
        return x


def one_floor(x: torch.Tensor, up: torch.Tensor, down: torch.Tensor) -> torch.Tensor:
    """The thinking part of a floor on one single chip."""
    return x + torch.relu(x @ up) @ down


def side_by_side(x: torch.Tensor, up: torch.Tensor, down: torch.Tensor, cs: list[Chip]) -> torch.Tensor:
    """Tensor parallel: every table is cut into strips. All chips work on the same word at the same time, and at the end, they add up their parts."""
    for c, a, b in zip(cs, up.chunk(len(cs), 1), down.chunk(len(cs), 0), strict=True):
        c.tables = {"up": a, "down": b}
    parts = [torch.relu(x @ c.tables["up"]) @ c.tables["down"] for c in cs]
    total = torch.stack(parts).sum(0)
    for c in cs:
        c.get(total)
    return x + total


def one_after_the_other(x: torch.Tensor, floors: list[tuple[torch.Tensor, torch.Tensor]], cs: list[Chip]) -> torch.Tensor:
    """Pipeline: every chip has some of the floors, and hands its result on to the next."""
    each = ceil(len(floors) / len(cs))
    for i, c in enumerate(cs):
        x = c.get(x)
        for up, down in floors[i * each : (i + 1) * each]:
            x = one_floor(x, up, down)
    return x


def queue(lengths: list[int], places: int, at_once: bool) -> tuple[int, float]:
    """People ask questions, and the answers have different lengths. Either a group of them has to wait until the slowest has finished,
    or the next person moves up at once (continuous batching). Returns the steps, and which share of the places was busy."""
    waiting, inside, steps, busy = list(lengths), [], 0, 0
    while waiting or inside:
        if at_once or not inside:
            while waiting and len(inside) < places:
                inside.append(waiting.pop(0))
        steps += 1
        busy += len(inside)
        inside = [n - 1 for n in inside if n > 1]
    return steps, busy / (steps * places)
