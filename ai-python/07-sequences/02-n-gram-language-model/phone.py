"""A phone that guesses the next word: it only counts which word came after which."""

import math
import random
from collections import Counter, defaultdict

MESSAGES = """
i am on my way home
i am on the bus
i am at home now
i am at the station
i am so tired today
i am late because of the bus
i will be home soon
i will be late today
i will call you later
i will call you tomorrow
see you at the station
see you at home
see you tomorrow
see you soon
are you at home
are you on the bus
are you on your way
can you call me later
can you buy bread on your way home
can you buy milk and bread
do you want to eat pizza tonight
do you want to go to the cinema
do you want to go home
the bus is late again
the bus is very full today
the train is late
we are at the cinema now
we are on our way to you
we will be home soon
we want to eat pizza tonight
let us go to the cinema tomorrow
let us eat at home tonight
thank you so much
thank you for the pizza
call me when you are home
call me when you are at the station
""".strip().split("\n")


class Phone:
    """Remembers for the last n - 1 words what came next, and how often."""

    def __init__(self, n: int, messages: list[str] = MESSAGES) -> None:
        self.n = n
        self.after: dict[tuple[str, ...], Counter[str]] = defaultdict(Counter)
        for m in messages:
            line = ["<start>"] * (n - 1) + m.split() + ["<end>"]
            for i in range(n - 1, len(line)):
                for k in range(n):                       # also for shorter memories, down to none at all
                    self.after[tuple(line[i - k : i])][line[i]] += 1
        self.words = sorted(self.after[()])

    def chance(self, word: str, before: tuple[str, ...]) -> float:
        """How likely is this word next? What was counted is mixed with the answer of a shorter memory, so nothing is ever impossible."""
        if not before:
            seen = self.after[()]
            return (seen[word] + 1) / (sum(seen.values()) + len(self.words) + 1)
        seen = self.after.get(before)
        shorter = self.chance(word, before[1:])
        if not seen:
            return shorter
        total, kinds = sum(seen.values()), len(seen)
        return (seen[word] + kinds * shorter) / (total + kinds)

    def before(self, text: str) -> tuple[str, ...]:
        line = ["<start>"] * (self.n - 1) + text.split()
        return tuple(line[len(line) - self.n + 1 :])

    def suggest(self, text: str, how_many: int = 3) -> list[tuple[str, float]]:
        """The words above the keyboard."""
        b = self.before(text)
        ranked = sorted(((self.chance(w, b), w) for w in self.words if w != "<end>"), key=lambda p: (-p[0], p[1]))
        return [(w, p) for p, w in ranked[:how_many]]

    def surprise(self, messages: list[str]) -> float:
        """Perplexity: between how many equally likely words does the phone waver on average? Low is good."""
        total, count = 0.0, 0
        for m in messages:
            line = ["<start>"] * (self.n - 1) + m.split() + ["<end>"]
            for i in range(self.n - 1, len(line)):
                total -= math.log(self.chance(line[i], tuple(line[i - self.n + 1 : i])))
                count += 1
        return math.exp(total / count)

    def write(self, start: str, r: random.Random, courage: float = 1.0, longest: int = 12) -> str:
        """Goes on writing by itself. With little courage it takes the most likely words, and with a lot also rare ones."""
        text = start
        for _ in range(longest):
            b = self.before(text)
            weights = [self.chance(w, b) ** (1 / courage) for w in self.words]
            word = r.choices(self.words, weights)[0]
            if word == "<end>":
                break
            text = f"{text} {word}".strip()
        return text
