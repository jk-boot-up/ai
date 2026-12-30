"""Turns news articles into numbers: count the words, make rare words louder, and compare the directions."""

import math
import re
from collections import Counter

ARTICLES = [
    ("sport", "The home team won the final after a late goal in the second half"),
    ("sport", "The runner broke the world record and won gold at the games"),
    ("sport", "The coach praised the young striker after the goal against the old rival"),
    ("sport", "Fans filled the stadium for the final match of the season"),
    ("sport", "The goalkeeper saved two shots and the team reached the final"),
    ("sport", "The tennis player lost the match after three hours in the heat"),
    ("weather", "Heavy rain and strong wind are expected along the coast tonight"),
    ("weather", "The storm brought snow to the mountains and ice to the roads"),
    ("weather", "After a week of rain the sun returns and it gets warm"),
    ("weather", "Fog in the morning, sun in the afternoon and a cold night"),
    ("weather", "The heat stays, and no rain is expected before the end of the week"),
    ("weather", "A strong storm with wind and hail crossed the coast in the night"),
    ("money", "The bank raised interest rates and shares fell on the market"),
    ("money", "Prices for bread and milk rose again, and people save more money"),
    ("money", "The company sold more cars and its shares rose to a record"),
    ("money", "The market expects lower interest rates at the end of the year"),
    ("money", "The bank lost money after the price of oil fell"),
    ("money", "Workers ask for higher wages because prices rose all year"),
]
NEW = [
    ("sport", "A late goal decided the match in front of the home fans"),
    ("weather", "Snow and strong wind in the mountains tonight"),
    ("money", "Shares of the bank fell after interest rates rose"),
    ("sport", "The striker of the young team scored twice in the final"),
    ("weather", "Rain in the morning and fog in the night"),
    ("money", "People pay higher prices for oil and bread"),
]


def words(text: str) -> list[str]:
    """Small letters, and only whole words."""
    return re.findall(r"[a-z]+", text.lower())


class Counter2D:
    """Knows how many articles each word is in, and turns any text into numbers."""

    def __init__(self, texts: list[str]) -> None:
        self.texts = len(texts)
        self.in_how_many = Counter(w for t in texts for w in set(words(t)))
        self.vocabulary = sorted(self.in_how_many)

    def count(self, text: str) -> dict[str, float]:
        """A bag of words: only how often each word occurs. The order is lost, and so are words that were never seen."""
        return {w: float(n) for w, n in Counter(words(text)).items() if w in self.in_how_many}

    def loudness(self, word: str) -> float:
        """A word that is in every article says nothing. A rare word says a lot."""
        return math.log((1 + self.texts) / (1 + self.in_how_many[word])) + 1

    def weigh(self, text: str) -> dict[str, float]:
        """Counts times loudness, and then made equally long, so that a long article does not win just because it is long."""
        v = {w: n * self.loudness(w) for w, n in self.count(text).items()}
        length = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / length for w, x in v.items()}


def alike(a: dict[str, float], b: dict[str, float]) -> float:
    """The cosine of the angle: 1 means the same direction, 0 means no word in common."""
    down = math.sqrt(sum(x * x for x in a.values())) * math.sqrt(sum(x * x for x in b.values()))
    return sum(x * b.get(w, 0.0) for w, x in a.items()) / down if down else 0.0


def guess(text: str, table: Counter2D, known: list[tuple[str, str]], weighed: bool = True, k: int = 3) -> tuple[str, list[tuple[float, str]]]:
    """Asks the k most similar articles what they are about. Each vote counts as much as the article is alike."""
    turn = table.weigh if weighed else table.count
    v = turn(text)
    near = sorted(((alike(v, turn(t)), kind, t) for kind, t in known), reverse=True)[:k]
    votes: Counter[str] = Counter()
    for score, kind, _ in near:
        votes[kind] += score
    return votes.most_common(1)[0][0], [(score, t) for score, _, t in near]
