"""A listener that understands nothing: patterns, turned words, and answers with a blank."""

import re
from dataclasses import dataclass, field

TURN = {"i": "you", "me": "you", "my": "your", "mine": "yours", "am": "are", "i'm": "you are",
        "you": "I", "your": "my", "yours": "mine", "are": "am", "myself": "yourself"}


@dataclass
class Pattern:
    """A pattern with a * for "any words", and answers in which {} is filled with these words. The answers take turns."""

    text: str
    answers: list[str]
    weight: int = 1
    used: int = field(default=0)

    def match(self, words: str) -> str | None:
        """What the star stands for, or None if the pattern does not fit."""
        pieces = [re.escape(piece.strip()) for piece in self.text.split("*")]
        found = re.search(r"\b" + r"\b\s*(.*)\s*\b".join(pieces) if len(pieces) > 1 else r"\b" + pieces[0] + r"\b", words, re.IGNORECASE)
        return None if not found else (found.group(1) if found.groups() else "").strip()

    def answer(self, rest: str) -> str:
        text = self.answers[self.used % len(self.answers)]
        self.used += 1
        return text.format(turn(rest))


PATTERNS = [
    Pattern("I am *", ["How long have you been {}?", "Do you like being {}?"], 3),
    Pattern("I feel *", ["Do you often feel {}?", "What makes you feel {}?"], 3),
    Pattern("I want *", ["What would it mean to you to get {}?"], 3),
    Pattern("my *", ["Tell me more about your {}."], 2),
    Pattern("because *", ["Is that the real reason?"], 4),
    Pattern("are you *", ["Would it help you if I were {}?"], 5),
    Pattern("mother", ["Tell me about your family."], 6),
    Pattern("computer", ["Do machines worry you?"], 7),
]
GO_ON = ["I see. Please go on.", "That is interesting. Can you say more?", "And how does that make you feel?"]


def turn(words: str) -> str:
    """Turns the point of view round: "my dog bites me" becomes "your dog bites you"."""
    return " ".join(TURN.get(word.lower(), word) for word in words.split())


@dataclass
class Listener:
    patterns: list[Pattern] = field(default_factory=lambda: [Pattern(p.text, p.answers, p.weight) for p in PATTERNS])
    lost: int = 0

    def reply(self, sentence: str) -> str:
        """The answer of the heaviest pattern that fits. If none fits, something that always fits. O(patterns * words)."""
        words = re.sub(r"[^\w\s']", "", sentence).strip()
        for pattern in sorted(self.patterns, key=lambda p: -p.weight):
            rest = pattern.match(words)
            if rest is not None and (rest or "{}" not in pattern.answers[0]):
                return pattern.answer(rest)
        self.lost += 1
        return GO_ON[(self.lost - 1) % len(GO_ON)]
