"""How many yes or no questions does it take? Information, entropy, and the best order of questions."""

import heapq
import math

Chances = dict[str, float]


def information(chance: float) -> float:
    """How surprising something is, in bits: 1 for a coin toss, 0 for something certain."""
    if not 0 < chance <= 1:
        raise ValueError("a chance above 0, up to 1, is needed")
    return math.log2(1 / chance)


def entropy(chances: Chances) -> float:
    """The average surprise. No way of asking needs fewer questions on average."""
    return sum(p * information(p) for p in chances.values() if p > 0)


def cross_entropy(truth: Chances, belief: Chances) -> float:
    """The average surprise of somebody who believes the wrong chances. Never less than the entropy of the truth."""
    return sum(p * information(belief[name]) for name, p in truth.items() if p > 0)


def best_questions(chances: Chances) -> dict[str, str]:
    """The answers (1 for yes, 0 for no) that lead to each animal, by Huffman's method.

    Again and again, the two least likely groups are put together. O(n log n) with a heap.
    """
    heap = [(p, i, [name]) for i, (name, p) in enumerate(chances.items())]
    heapq.heapify(heap)
    answers = dict.fromkeys(chances, "")
    count = len(heap)
    while len(heap) > 1:
        (p, _, rare), (q, _, common) = heapq.heappop(heap), heapq.heappop(heap)
        for name in rare:
            answers[name] = "0" + answers[name]
        for name in common:
            answers[name] = "1" + answers[name]
        heapq.heappush(heap, (p + q, count, rare + common))
        count += 1
    return answers


def average_questions(chances: Chances, answers: dict[str, str]) -> float:
    return sum(p * len(answers[name]) for name, p in chances.items())
