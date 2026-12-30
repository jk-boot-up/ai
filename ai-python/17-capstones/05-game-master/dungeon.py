"""A small adventure with three helpers: a guardian who has taught himself to play, a storyteller, and a painter. A plain program holds the truth."""

import json
import random
from dataclasses import dataclass, field

import torch
from model import text
from wish import COLOURS, PLACES, SHAPES, Painter, Wish, drawn, learn, paint, recognise
from wish import text as in_words

STONES, TAKE = 13, (1, 2, 3)  # who takes the last stone wins


class Guardian:
    """Knows nothing but the rules in the beginning, and plays against himself. For each situation, he remembers how good each move was."""

    def __init__(self, games: int, seed: int = 0) -> None:
        self.r = random.Random(seed)
        self.good = {n: {k: 0.0 for k in TAKE if k <= n} for n in range(1, STONES + 1)}
        for i in range(games):
            self._practise(1 - i / games)

    def _practise(self, curious: float) -> None:
        n, moves = STONES, []
        while n:
            k = self.r.choice(list(self.good[n])) if self.r.random() < curious else self.move(n)
            moves.append((n, k))
            n -= k
        won = 1.0  # whoever moved last has won, and before that it alternates
        for n, k in reversed(moves):
            self.good[n][k] += 0.2 * (won - self.good[n][k])
            won = -won

    def move(self, n: int) -> int:
        return max(self.good[n], key=lambda k: self.good[n][k])

    def perfect(self) -> float:
        """In how many situations that can be won does he find the winning move? It always leaves a multiple of four."""
        can = [n for n in self.good if n % 4]
        return sum(self.move(n) == n % 4 for n in can) / len(can)


def duel(guardian: Guardian, player, starts: bool) -> tuple[bool, list[int]]:
    """Has the player won? And how many stones were there after each move?"""
    n, turn, history = STONES, starts, []
    while n:
        k = player(n) if turn else guardian.move(n)
        if k not in TAKE or k > n:
            raise ValueError("this move does not exist")
        n -= k
        history.append(n)
        turn = not turn
    return not turn, history


def person(care: float, seed: int = 0):
    """A player for trying it out: with a certain probability, they find the best move, and otherwise they take any."""
    r = random.Random(seed)
    return lambda n: n % 4 if n % 4 and r.random() < care else r.choice([k for k in TAKE if k <= n])


@dataclass
class Master:
    """Holds everything together. The truth is in here, and not in the story."""

    painter: Painter
    guardians: list[Guardian]
    level: int = 1
    bag: list[str] = field(default_factory=list)
    wins: int = 0
    rounds: int = 0

    def adapt(self, won: bool) -> None:
        """Too easy is boring, and too difficult is no fun. So the next guardian depends on how the last game went."""
        self.level = min(len(self.guardians) - 1, self.level + 1) if won else max(0, self.level - 1)

    def treasure(self, room: str) -> Wish:
        """The storyteller may decide what is hidden there, but only from things that the painter knows."""
        form = {"type": "object", "properties": {"colour": {"enum": list(COLOURS)}, "shape": {"enum": list(SHAPES)}}, "required": ["colour", "shape"]}
        a = json.loads(
            text(
                f"Room: {room}",
                "You invent treasures for a game. Which colour and which shape does the magic sign in this room have? Choose what suits the room.",
                40,
                form,
            )
        )
        return a["colour"], a["shape"], list(PLACES)[self.rounds % 4]

    def picture(self, w: Wish) -> tuple[torch.Tensor, bool]:
        """Lets the painter paint, and a strict judge looks whether it is really what was asked for."""
        x = paint(self.painter, [in_words(w)])
        return x, recognise(x)[0] == w

    def tell(self, room: str, won: bool, w: Wish) -> str:
        """The storyteller hears what has happened, and may only dress it up."""
        what = f"The hero beat the guardian and now owns the {w[0]} {w[1]}." if won else "The guardian won. The hero leaves with empty hands."
        rules = """You tell an adventure to children. Tell what happened in this room in two short sentences.
Change nothing about who won. Do not add other treasures."""
        return " ".join(text(f"Room: {room}. What happened: {what}", rules, 80).split())

    def play(self, room: str, player, starts: bool) -> dict:
        w = self.treasure(room)
        won, history = duel(self.guardians[self.level], player, starts)
        level = self.level
        self.rounds, self.wins = self.rounds + 1, self.wins + won
        x, right = self.picture(w)
        if won:
            self.bag.append(f"{w[0]} {w[1]}")
        self.adapt(won)
        return {
            "room": room,
            "level": level,
            "won": won,
            "stones": history,
            "wish": w,
            "picture": drawn(x),
            "right": right,
            "story": self.tell(room, won, w),
        }


def honest(story: str, won: bool, wish: Wish) -> bool:
    """Does the story say the same as the books? A winner must hold the treasure, and a loser must not."""
    low = story.lower()
    has = wish[0] in low and wish[1] in low
    return has if won else not has


def ready(steps: int = 1600) -> Painter:
    torch.set_num_threads(1)
    p = Painter()
    learn(p, steps)
    return p


def evening(care: float, adaptive: bool, guardians: list[Guardian], games: int = 200) -> float:
    """How often does a player win if the guardian adapts, and how often if he is always the strongest one?"""
    level, wins, player = 1, 0, person(care, 5)
    for i in range(games):
        won, _ = duel(guardians[level if adaptive else -1], player, i % 2 == 0)
        wins += won
        level = min(len(guardians) - 1, level + 1) if won else max(0, level - 1)
    return wins / games
