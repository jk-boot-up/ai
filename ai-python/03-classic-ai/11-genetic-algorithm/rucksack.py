"""Packing a rucksack by evolution: many packings, the better ones have children, and children differ a little."""

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Thing:
    name: str
    weight: int
    value: int


Packing = tuple[bool, ...]                 # for each thing: is it in the rucksack?


def value(packing: Packing, things: list[Thing], limit: int) -> int:
    """The value of all packed things. If they are too heavy, the packing is worth nothing or less."""
    weight = sum(t.weight for t, packed in zip(things, packing, strict=True) if packed)
    if weight > limit:
        return limit - weight
    return sum(t.value for t, packed in zip(things, packing, strict=True) if packed)


def child(mother: Packing, father: Packing, rng: random.Random, change: float) -> Packing:
    """Each thing is taken from the mother or from the father, and now and then one is flipped by chance."""
    return tuple((m if rng.random() < 0.5 else f) != (rng.random() < change) for m, f in zip(mother, father, strict=True))


def parent(people: list[Packing], worth: dict[Packing, int], rng: random.Random, rivals: int = 3) -> Packing:
    """A small contest: three are drawn by chance, and the best of them becomes a parent."""
    return max(rng.sample(people, rivals), key=worth.get)


def evolve(things: list[Thing], limit: int, generations: int, size: int, rng: random.Random, change: float = 0.05) -> list[Packing]:
    """Returns the best packing of each generation. O(generations * size * things)."""
    people = [tuple(rng.random() < 0.3 for _ in things) for _ in range(size)]
    best = []
    for _ in range(generations):
        worth = {p: value(p, things, limit) for p in people}
        ranked = sorted(people, key=lambda p: -worth[p])
        best.append(ranked[0])
        people = ranked[:2] + [child(parent(people, worth, rng), parent(people, worth, rng), rng, change) for _ in range(size - 2)]
    return best


def exact(things: list[Thing], limit: int) -> int:
    """The best value there is, by dynamic programming. O(things * limit), so it only works for small whole weights."""
    row = [0] * (limit + 1)
    for thing in things:
        for w in range(limit, thing.weight - 1, -1):
            row[w] = max(row[w], row[w - thing.weight] + thing.value)
    return row[limit]
