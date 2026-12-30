"""Finding a recipe by meaning: words that live among the same neighbours get neighbouring places on a map."""

import numpy as np

KITCHEN = {      # what a recipe says, and how people ask for it
    "soup": ("soup broth lentils carrots leek simmer ladle pot", "warm steaming cold winter evening freezing cosy sniffles"),
    "sweet": ("cake chocolate sugar butter tart apples cream bake", "birthday party dessert treat celebrate guests candles sweet"),
    "salad": ("lettuce cucumber radish leaves vinegar olive salad herbs", "light summer heat fresh healthy crisp hot lunch"),
    "morning": ("porridge oats eggs toast honey pancakes milk jam", "breakfast early wake sunrise school sleepy start morning"),
    "pasta": ("spaghetti noodles tomatoes basil garlic parmesan boil sauce", "quick hurry minutes hungry fast kids simple children"),
    "drink": ("lemons mint ice berries juice squeeze syrup glass", "thirsty cool refreshing sip garden thirst straw drink"),
}
FILLER = "a the for and with some in to we is of on it my".split()
RECIPES = [("lentil pot", "lentils carrots leek simmer"), ("leek broth", "leek broth ladle pot"), ("carrot soup", "carrots soup cream simmer"),
           ("chocolate cake", "chocolate butter sugar bake"), ("apple tart", "apples tart butter bake"), ("cream slices", "cream sugar butter bake"),
           ("green bowl", "lettuce cucumber herbs vinegar"), ("radish plate", "radish leaves olive vinegar"), ("herb salad", "herbs leaves salad olive"),
           ("oat bowl", "porridge oats milk honey"), ("jam pancakes", "pancakes eggs milk jam"), ("egg on toast", "eggs toast butter"),
           ("red spaghetti", "spaghetti tomatoes basil boil"), ("garlic noodles", "noodles garlic parmesan boil"), ("basil sauce", "basil garlic sauce olive"),
           ("mint lemonade", "lemons mint ice syrup"), ("berry juice", "berries juice ice squeeze"), ("lemon ice", "lemons ice glass syrup")]
KIND = [k for k in KITCHEN for _ in range(3)]
QUESTIONS = [("something warm for a cold evening", "soup"), ("it is freezing and i have the sniffles", "soup"), ("a cosy winter evening", "soup"),
             ("a treat for my birthday party", "sweet"), ("dessert for the guests", "sweet"), ("we celebrate with candles", "sweet"),
             ("a light lunch in the summer heat", "salad"), ("fresh and healthy", "salad"), ("something crisp for a hot day", "salad"),
             ("still sleepy before school", "morning"), ("an early start", "morning"), ("what to eat when i wake up at sunrise", "morning"),
             ("quick because the kids are hungry", "pasta"), ("i am in a hurry", "pasta"), ("simple and fast for children", "pasta"),
             ("i am so thirsty", "drink"), ("something cool to sip in the garden", "drink"), ("refreshing with a straw", "drink")]


def talk(n: int = 6000, seed: int = 0) -> list[list[str]]:
    """What people say about food, all day long: often about one kind of dish in general, and often about one certain recipe."""
    rng, kinds, out = np.random.default_rng(seed), list(KITCHEN), []
    for _ in range(n):
        if rng.random() < 0.5:
            words = " ".join(KITCHEN[kinds[rng.integers(len(kinds))]]).split()
            said = rng.choice(words, 4, replace=False)
        else:
            r = rng.integers(len(RECIPES))
            said = [*rng.choice(RECIPES[r][1].split(), 3, replace=False), rng.choice(KITCHEN[KIND[r]][1].split())]
        out.append([*said, *rng.choice(FILLER, 4)])
        rng.shuffle(out[-1])
    return out


class Places:
    """Each word gets a place, learned only from the company it keeps."""

    def __init__(self, sentences: list[list[str]], size: int = 24) -> None:
        self.words = sorted({w for s in sentences for w in s})
        self.number = {w: i for i, w in enumerate(self.words)}
        n = len(self.words)
        there = np.zeros((len(sentences), n))
        for row, s in enumerate(sentences):
            there[row, [self.number[w] for w in s]] = 1
        together = there.T @ there
        np.fill_diagonal(together, 0)
        often = together.sum(0)
        with np.errstate(divide="ignore"):
            more = np.log(together * often.sum() / np.outer(often, often))      # met more often than by chance?
        u, s, _ = np.linalg.svd(np.maximum(more, 0))
        self.place = u[:, :size] * np.sqrt(s[:size])
        self.weight = np.log(len(sentences) / there.sum(0))                      # words that are everywhere say little

    def of(self, text: str) -> np.ndarray:
        """The place of a text: the middle of its words, as a direction of length one. Unknown words are left out."""
        known = [self.number[w] for w in text.lower().split() if w in self.number]
        v = (self.place[known] * self.weight[known, None]).sum(0) if known else np.zeros(self.place.shape[1])
        long = np.linalg.norm(v)
        return v / long if long else v

    def alike(self, a: str, b: str) -> float:
        return float(self.of(a) @ self.of(b))

    def neighbours(self, word: str, n: int = 3) -> list[str]:
        near = np.array([self.alike(word, w) for w in self.words])
        return [self.words[i] for i in np.argsort(-near, kind="stable") if self.words[i] != word][:n]


def same_words(question: str, recipe: str) -> int:
    """The old way: how many words do they share?"""
    return len(set(question.lower().split()) & set(recipe.split()))


class Shelf:
    """All recipes, each with its place. The places are worked out once, and then only compared."""

    def __init__(self, places: Places, recipes: list[tuple[str, str]]) -> None:
        self.places, self.recipes = places, recipes
        self.table = np.array([places.of(text) for _, text in recipes])

    def search(self, question: str, best: int = 3) -> list[tuple[str, float]]:
        near = self.table @ self.places.of(question)
        return [(self.recipes[i][0], float(near[i])) for i in np.argsort(-near, kind="stable")[:best]]


def right_kind(first: str | None, kind: str) -> bool:
    return first is not None and dict(zip([n for n, _ in RECIPES], KIND, strict=True))[first] == kind
