"""A game learned only by playing against itself: a table of positions, and a search that thinks ahead by trying."""

import math
import random

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
EMPTY = "." * 9


def winner(b: str) -> str | None:
    """X, O, "draw", or None if the game goes on."""
    for i, j, k in LINES:
        if b[i] != "." and b[i] == b[j] == b[k]:
            return b[i]
    return None if "." in b else "draw"


def turn(b: str) -> str:
    return "X" if b.count("X") == b.count("O") else "O"


def moves(b: str) -> list[int]:
    return [i for i, x in enumerate(b) if x == "."]


def put(b: str, i: int) -> str:
    return b[:i] + turn(b) + b[i + 1 :]


class Learner:
    """Remembers how good each position is for the one who has just moved: 1 is won, 0 is lost."""

    def __init__(self, seed: int = 0) -> None:
        self.value: dict[str, float] = {}
        self.r = random.Random(seed)

    def of(self, b: str) -> float:
        w = winner(b)
        if w:
            return 0.5 if w == "draw" else 1.0            # whoever has just moved has won
        return self.value.get(b, 0.5)

    def choose(self, b: str, curious: float = 0.0) -> int:
        if self.r.random() < curious:
            return self.r.choice(moves(b))
        best = max(self.of(put(b, i)) for i in moves(b))
        return self.r.choice([i for i in moves(b) if self.of(put(b, i)) == best])

    def play_against_yourself(self, games: int, curious: float = 0.2, step: float = 0.2) -> None:
        """Both sides are played by the same learner. A position is as good as the best answer to it is bad."""
        for _ in range(games):
            b = EMPTY
            while not winner(b):
                b = put(b, self.choose(b, curious))
                if not winner(b):
                    answer = max(self.of(put(b, i)) for i in moves(b))
                    self.value[b] = self.of(b) + step * (1 - answer - self.of(b))


class Node:
    """A position in the tree of thought: how often it was visited, and how often the one who moved there has won."""

    def __init__(self, b: str) -> None:
        self.b, self.visits, self.won, self.next = b, 0, 0.0, {}


def think(b: str, tries: int, r: random.Random, bold: float = 1.0) -> tuple[int, dict[int, int]]:
    """Monte Carlo tree search. Again and again: walk down where it looks promising, add one position, play to the end at random,
    and tell everybody on the way who has won. In the end it takes the move that was visited most."""
    root = Node(b)
    for _ in range(tries):
        node, way = root, [root]
        while not winner(node.b) and len(node.next) == len(moves(node.b)):
            total = math.log(node.visits)
            node = max(node.next.values(), key=lambda n: n.won / n.visits + bold * math.sqrt(total / n.visits))
            way.append(node)
        if not winner(node.b):
            i = r.choice([m for m in moves(node.b) if m not in node.next])
            node.next[i] = Node(put(node.b, i))
            node = node.next[i]
            way.append(node)
        end = node.b
        while not winner(end):
            end = put(end, r.choice(moves(end)))
        w = winner(end)
        for n in way:
            just_moved = "O" if turn(n.b) == "X" else "X"
            n.visits += 1
            n.won += 0.5 if w == "draw" else float(w == just_moved)
    return max(root.next, key=lambda i: root.next[i].visits), {i: n.visits for i, n in sorted(root.next.items())}


def match(x, o, games: int) -> tuple[int, int, int]:
    """Lets two players (functions from a position to a move) play. Returns how often X won, a draw, and how often O won."""
    count = {"X": 0, "draw": 0, "O": 0}
    for _ in range(games):
        b = EMPTY
        while not winner(b):
            b = put(b, (x if turn(b) == "X" else o)(b))
        count[winner(b)] += 1
    return count["X"], count["draw"], count["O"]
