"""Two kinds of search, and a language model that takes a second look at the results."""

import json

import numpy as np
from model import places, text
from sklearn.feature_extraction.text import TfidfVectorizer

RECIPES = {
    "lentil soup": "Simmer lentils, carrots and leek in broth for half an hour. Order number 4071.",
    "chicken broth": "Boil a chicken with onions, and pour off the clear liquid. Order number 4072.",
    "chocolate cake": "Melt dark chocolate with butter, add eggs and flour, and bake. Order number 4073.",
    "apple tart": "Lay slices of apple on pastry, sprinkle with sugar, and bake. Order number 4074.",
    "green salad": "Wash lettuce and cucumber, and add oil and vinegar. Order number 4075.",
    "tomato salad": "Slice ripe tomatoes, and add basil and olive oil. Order number 4076.",
    "oat porridge": "Cook oats in milk, and stir in some honey. Order number 4077.",
    "scrambled eggs": "Stir eggs in a hot pan with a little butter. Order number 4078.",
    "garlic noodles": "Boil noodles, and toss them in garlic and oil. Order number 4079.",
    "lemonade": "Squeeze lemons, and add sugar, water and ice. Order number 4080.",
    "peppermint tea": "Pour boiling water over fresh mint leaves. Order number 4081.",
    "fish curry": "Fry chillies and ginger, add coconut milk and pieces of cod. Order number 4082.",
}
NAMES = list(RECIPES)
TEXTS = [f"{n}: {t}" for n, t in RECIPES.items()]
MEANT = [
    ("I have a cold and want something hot", {"lentil soup", "chicken broth", "peppermint tea"}),
    ("a sweet surprise for a birthday party", {"chocolate cake", "apple tart"}),
    ("something light on a hot summer day", {"green salad", "tomato salad", "lemonade"}),
    ("what can I eat for breakfast", {"oat porridge", "scrambled eggs"}),
    ("I like it really spicy", {"fish curry"}),
    ("something cold to drink", {"lemonade"}),
    ("a dessert without chocolate", {"apple tart"}),
    ("seafood", {"fish curry"}),
]
NUMBERS = [
    (f"please send me number {n}", {name})
    for n, name in ((4073, "chocolate cake"), (4076, "tomato salad"), (4079, "garlic noodles"), (4082, "fish curry"))
]
WORDS = TfidfVectorizer(token_pattern=r"[a-z0-9]+", stop_words="english", max_df=0.9)  # a word that is in every text says nothing
TABLE = WORDS.fit_transform(TEXTS)


def by_words(question: str) -> list[int]:
    s = (TABLE @ WORDS.transform([question]).T).toarray().ravel()
    return [i for i in np.argsort(-s, kind="stable").tolist() if s[i] > 0]


def by_meaning(question: str) -> list[int]:
    return np.argsort(-(places(TEXTS) @ places([question])[0]), kind="stable").tolist()


def together(question: str, calm: int = 10) -> list[int]:
    """Joins both lists by rank."""
    points = np.zeros(len(NAMES))
    for ranks in (by_words(question), by_meaning(question)):
        for r, i in enumerate(ranks):
            points[i] += 1 / (calm + r)
    return np.argsort(-points, kind="stable").tolist()


def second_look(question: str, candidates: list[int]) -> list[int]:
    """The language model reads the question and the candidates, and chooses one. It can only name what is on the list."""
    names = [NAMES[i] for i in candidates]
    form = {"type": "object", "properties": {"choice": {"enum": names}}, "required": ["choice"]}
    task = f"A guest says: {question}\n\nDishes:\n" + "\n".join(f"- {TEXTS[i]}" for i in candidates) + "\n\nWhich dish fits best?"
    first = json.loads(text(task, "You are a good waiter. Choose the dish that the guest would be happy with.", 30, form))["choice"]
    return sorted(candidates, key=lambda i: NAMES[i] != first)


def careful(question: str, n: int = 4) -> list[int]:
    return second_look(question, together(question)[:n])


def score(way, asked: list[tuple[str, set[str]]]) -> int:
    """For how many questions does the very first dish fit?"""
    return sum(bool(r := way(q)) and NAMES[r[0]] in fits for q, fits in asked)
