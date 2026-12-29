"""Sorting out spam: how often does each word appear in spam, and how often in good mail?"""

import math
import re
from collections import Counter
from dataclasses import dataclass, field


def words(mail: str) -> list[str]:
    return re.findall(r"[a-z']+", mail.lower())


@dataclass
class SpamFilter:
    """Learns by counting. It is called naive because it treats all words as if they had nothing to do with each other."""

    counts: dict[bool, Counter] = field(default_factory=lambda: {True: Counter(), False: Counter()})
    mails: dict[bool, int] = field(default_factory=lambda: {True: 0, False: 0})

    def learn(self, mail: str, spam: bool) -> None:
        """One look at the mail is enough, and it can go on learning for ever. O(words)."""
        self.counts[spam].update(words(mail))
        self.mails[spam] += 1

    def chance_of_word(self, word: str, spam: bool) -> float:
        """Every word is counted once more than it was seen, so that no chance is ever zero (Laplace)."""
        vocabulary = len(set(self.counts[True]) | set(self.counts[False]))
        return (self.counts[spam][word] + 1) / (sum(self.counts[spam].values()) + vocabulary)

    def weight(self, word: str) -> float:
        """Above 0: speaks for spam. Below 0: speaks against it."""
        return math.log(self.chance_of_word(word, True) / self.chance_of_word(word, False))

    def chance(self, mail: str) -> float:
        """How likely the mail is spam. Logarithms are added, because a product of many small numbers would become zero."""
        score = math.log(self.mails[True] / self.mails[False])
        score += sum(self.weight(word) for word in words(mail) if self.counts[True][word] or self.counts[False][word])
        return 1 / (1 + math.exp(-max(-500.0, min(500.0, score))))
