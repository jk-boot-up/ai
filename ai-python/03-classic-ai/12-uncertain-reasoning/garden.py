"""A small network of causes: rain, a sprinkler, wet grass. It answers questions about what cannot be seen."""

import random
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Node:
    """One thing that is true or false, its causes, and how likely it is for each combination of them."""

    name: str
    causes: tuple[str, ...]
    chance: dict[tuple[bool, ...], float]


class Network:
    """The nodes stand in an order in which causes come before their effects."""

    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes

    def world(self, truth: dict[str, bool]) -> float:
        """How likely one complete world is: multiply along the network."""
        total = 1.0
        for node in self.nodes:
            p = node.chance[tuple(truth[c] for c in node.causes)]
            total *= p if truth[node.name] else 1 - p
        return total

    def ask(self, question: str, seen: dict[str, bool] | None = None) -> float:
        """How likely is it, now that we have seen this? Adds up all worlds that fit. O(2^nodes)."""
        fits = yes = 0.0
        for values in product([True, False], repeat=len(self.nodes)):
            truth = dict(zip((n.name for n in self.nodes), values, strict=True))
            if all(truth[name] == value for name, value in (seen or {}).items()):
                p = self.world(truth)
                fits += p
                yes += p * truth[question]
        if fits == 0:
            raise ValueError("what was seen is impossible in this network")
        return yes / fits

    def play(self, question: str, seen: dict[str, bool], days: int, rng: random.Random) -> tuple[float, int]:
        """The same answer by trying it out: make up days, and keep only those that fit what was seen."""
        kept = yes = 0
        for _ in range(days):
            truth: dict[str, bool] = {}
            for node in self.nodes:
                truth[node.name] = rng.random() < node.chance[tuple(truth[c] for c in node.causes)]
            if all(truth[name] == value for name, value in seen.items()):
                kept += 1
                yes += truth[question]
        return (yes / kept if kept else 0.0), kept


GARDEN = Network([
    Node("rain", (), {(): 0.2}),
    Node("sprinkler", ("rain",), {(True,): 0.01, (False,): 0.4}),
    Node("wet grass", ("rain", "sprinkler"), {(True, True): 0.99, (True, False): 0.9, (False, True): 0.9, (False, False): 0.0}),
    Node("wet street", ("rain",), {(True,): 0.95, (False,): 0.05}),
])
