"""Self-play with a network: it guesses good moves and who will win, a search improves the guess, and the network learns from the search."""

import math
import random

import torch
from torch import nn

WIDTH, HEIGHT, NEED = 4, 4, 3                      # drop a stone into one of four columns; three in a row win


def rows_of_three() -> list[tuple[int, ...]]:
    out = []
    for r in range(HEIGHT):
        for c in range(WIDTH):
            for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                end = (r + dr * (NEED - 1), c + dc * (NEED - 1))
                if 0 <= end[0] < HEIGHT and 0 <= end[1] < WIDTH:
                    out.append(tuple((r + dr * k) * WIDTH + c + dc * k for k in range(NEED)))
    return out


LINES = rows_of_three()
Board = tuple[int, ...]                             # 1 is a stone of the one who has to move, -1 one of the other
EMPTY: Board = (0,) * (WIDTH * HEIGHT)


def moves(b: Board) -> list[int]:
    return [c for c in range(WIDTH) if b[c] == 0]


def drop(b: Board, c: int) -> Board:
    """The stone falls down, and then the board is seen with the eyes of the other player."""
    r = max(r for r in range(HEIGHT) if b[r * WIDTH + c] == 0)
    i = r * WIDTH + c
    return tuple(-(1 if k == i else x) for k, x in enumerate(b))


def ended(b: Board) -> float | None:
    """-1 if the other one has just won, 0 for a draw, None if the game goes on."""
    if any(all(b[i] == -1 for i in line) for line in LINES):
        return -1.0
    return None if any(x == 0 for x in b) else 0.0


class Brain(nn.Module):
    """Two answers from one look: how promising is each column, and who will win."""

    def __init__(self, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        n = WIDTH * HEIGHT
        self.body = nn.Sequential(nn.Linear(2 * n, 96), nn.ReLU(), nn.Linear(96, 96), nn.ReLU())
        self.move, self.win = nn.Linear(96, WIDTH), nn.Linear(96, 1)

    def forward(self, boards: list[Board]) -> tuple[torch.Tensor, torch.Tensor]:
        x = torch.tensor(boards, dtype=torch.float32)
        h = self.body(torch.cat([(x > 0).float(), (x < 0).float()], 1))
        return self.move(h), self.win(h)[:, 0].tanh()

    @torch.no_grad()
    def guess(self, b: Board) -> tuple[list[float], float]:
        m, w = self([b])
        m[0, [c for c in range(WIDTH) if b[c] != 0]] = -torch.inf
        return m[0].softmax(0).tolist(), w.item()


class Node:
    def __init__(self, b: Board, hope: float) -> None:
        self.b, self.hope, self.visits, self.total, self.next = b, hope, 0, 0.0, {}


def think(brain: Brain, b: Board, tries: int, r: random.Random | None = None) -> list[float]:
    """Like the search by hand, but the network says where to look first, and who will win. No random games any more.
    With `r`, a little chance is mixed in at the top, so that it does not always play the same game."""
    root = Node(b, 1.0)
    for _ in range(tries):
        node, way = root, [root]
        while node.next:
            up = math.sqrt(node.visits)
            node = max(node.next.values(), key=lambda n: (-n.total / n.visits if n.visits else 0) + 1.5 * n.hope * up / (1 + n.visits))
            way.append(node)
        value = ended(node.b)
        if value is None:
            hopes, value = brain.guess(node.b)
            if node is root and r:
                extra = [r.gammavariate(0.6, 1) for _ in range(WIDTH)]
                hopes = [0.75 * h + 0.25 * e / sum(extra) for h, e in zip(hopes, extra, strict=True)]
            node.next = {c: Node(drop(node.b, c), hopes[c]) for c in moves(node.b)}
        for n in reversed(way):                       # what is good for one is bad for the other
            n.visits += 1
            n.total += value
            value = -value
    return [root.next[c].visits / (tries - 1) if c in root.next else 0.0 for c in range(WIDTH)]


def self_play(brain: Brain, games: int, tries: int, r: random.Random) -> list[tuple[Board, list[float], float]]:
    """Plays against itself. Remembers each board, what the search thought of it, and who won in the end."""
    kept = []
    for _ in range(games):
        b, game = EMPTY, []
        while (end := ended(b)) is None:
            p = think(brain, b, tries, r)
            game.append((b, p))
            c = r.choices(range(WIDTH), p)[0] if len(game) < 6 else p.index(max(p))
            b = drop(b, c)
        for i, (b_, p) in enumerate(reversed(game)):
            kept.append((b_, p, -end if i % 2 == 0 else end))
    return kept


def mirror(k: tuple[Board, list[float], float]) -> tuple[Board, list[float], float]:
    """Left and right may be swapped. That makes two examples out of one."""
    b, p, w = k
    return tuple(b[r * WIDTH + WIDTH - 1 - c] for r in range(HEIGHT) for c in range(WIDTH)), p[::-1], w


def school(brain: Brain, rounds: int = 6, games: int = 20, tries: int = 25, seed: int = 0) -> list[float]:
    r, way, memory, history = random.Random(seed), torch.optim.Adam(brain.parameters(), 0.003, weight_decay=1e-4), [], []
    for _ in range(rounds):
        new = self_play(brain, games, tries, r)
        memory = (memory + new + [mirror(k) for k in new])[-4000:]
        for _ in range(60):
            part = r.sample(memory, min(64, len(memory)))
            m, w = brain([b for b, _, _ in part])
            goal, won = torch.tensor([p for _, p, _ in part]), torch.tensor([v for _, _, v in part])
            loss = -(goal * m.log_softmax(1)).sum(1).mean() + (w - won).square().mean()
            way.zero_grad()
            loss.backward()
            way.step()
        history.append(loss.item())
    return history


def match(first, second, games: int) -> tuple[int, int, int]:
    """Each player is a function from a board to a column. Returns wins of the first, draws, and wins of the second."""
    count = [0, 0, 0]
    for _ in range(games):
        b, n = EMPTY, 0
        while (end := ended(b)) is None:
            b, n = drop(b, (first if n % 2 == 0 else second)(b)), n + 1
        count[1 if end == 0 else (0 if n % 2 == 1 else 2)] += 1
    return count[0], count[1], count[2]
