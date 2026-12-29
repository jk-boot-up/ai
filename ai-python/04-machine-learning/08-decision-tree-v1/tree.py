"""Should we play tennis today? A tree of questions, grown from examples."""

import math
from collections import Counter
from dataclasses import dataclass, field

Day = dict[str, str]


@dataclass
class Node:
    """A leaf holds an answer; any other node holds a question and one branch for each reply."""

    answer: str
    question: str | None = None
    branches: dict[str, Node] = field(default_factory=dict)


def disorder(answers: list[str]) -> float:
    """The entropy: 0 if all answers are the same, 1 bit if yes and no are equally common."""
    counts = Counter(answers).values()
    return sum(c / len(answers) * math.log2(len(answers) / c) for c in counts)


def gain(days: list[Day], answers: list[str], question: str) -> float:
    """By how much a question clears up: the disorder before, minus the average disorder afterwards."""
    after = 0.0
    for reply in {day[question] for day in days}:
        part = [a for day, a in zip(days, answers, strict=True) if day[question] == reply]
        after += len(part) / len(answers) * disorder(part)
    return disorder(answers) - after


def grow(days: list[Day], answers: list[str], questions: list[str], deepest: int = 10, smallest: int = 1) -> Node:
    """Asks the best question, sorts the days by the reply, and does the same with each group. O(questions * days) for each level."""
    usual = Counter(answers).most_common(1)[0][0]
    if deepest == 0 or not questions or len(set(answers)) == 1 or len(days) < 2 * smallest:
        return Node(usual)
    best = max(questions, key=lambda q: gain(days, answers, q))
    if gain(days, answers, best) < 1e-12:
        return Node(usual)
    node = Node(usual, best)
    for reply in sorted({day[best] for day in days}):
        group = [(d, a) for d, a in zip(days, answers, strict=True) if d[best] == reply]
        node.branches[reply] = grow([d for d, _ in group], [a for _, a in group], [q for q in questions if q != best], deepest - 1, smallest)
    return node


def decide(node: Node, day: Day) -> str:
    """Follows the replies from the root to a leaf. A reply that was never seen ends at the usual answer so far."""
    while node.question and day.get(node.question) in node.branches:
        node = node.branches[day[node.question]]
    return node.answer


def show(node: Node, indent: str = "") -> list[str]:
    if not node.question:
        return [f"{indent}{node.answer}"]
    lines = []
    for reply, branch in node.branches.items():
        lines.append(f"{indent}{node.question} is {reply}:" + ("" if branch.question else f" {branch.answer}"))
        if branch.question:
            lines += show(branch, indent + "  ")
    return lines


def leaves(node: Node) -> int:
    return sum(map(leaves, node.branches.values())) if node.question else 1
