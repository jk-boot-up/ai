# Embedding Search

**Something warm for a cold evening, you say. No recipe contains these words. Still, every cook knows at once what you mean.**

![words with the same friends live close together](docs/images/tell-me-who-you-go-with.svg)

A search for words only finds what is written there. But people ask in their own words. A search by meaning gives each text a place on a map, and then takes whatever lies closest.

Here, you build such a search yourself, from the first sentence to the finished result. The words get their places only from the company they keep. Nothing has to be downloaded.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 50 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **embedding** | the place of a text on the map of meanings, as a row of numbers |
| **semantic search** | searching by meaning, not by letters |
| **cosine similarity** | how much two directions agree, from zero for not at all to one for completely |
| **co-occurrence** | how often two words turn up together |
| **PMI** | whether two words meet more often than by chance |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n sentences and w words | O(n · w² + w³) | the same | the same |
| Time to search r recipes, d numbers each | O(r · d) | O(r · d) | O(r · d) |
| Space | O((w + r) · d) | O((w + r) · d) | O((w + r) · d) |

The sentences are made up by the program, and each word belongs to one kind of dish. Real language is less tidy, so a real model needs far more text.

## The code

From [recipes.py](recipes.py):

```python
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
```

```python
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
```

```python
def of(self, text: str) -> np.ndarray:
    """The place of a text: the middle of its words, as a direction of length one. Unknown words are left out."""
    known = [self.number[w] for w in text.lower().split() if w in self.number]
    v = (self.place[known] * self.weight[known, None]).sum(0) if known else np.zeros(self.place.shape[1])
    long = np.linalg.norm(v)
    return v / long if long else v
```

```python
def alike(self, a: str, b: str) -> float:
    return float(self.of(a) @ self.of(b))
```

```python
def neighbours(self, word: str, n: int = 3) -> list[str]:
    near = np.array([self.alike(word, w) for w in self.words])
    return [self.words[i] for i in np.argsort(-near, kind="stable") if self.words[i] != word][:n]
```

```python
def same_words(question: str, recipe: str) -> int:
    """The old way: how many words do they share?"""
    return len(set(question.lower().split()) & set(recipe.split()))
```

```python
class Shelf:
    """All recipes, each with its place. The places are worked out once, and then only compared."""

    def __init__(self, places: Places, recipes: list[tuple[str, str]]) -> None:
        self.places, self.recipes = places, recipes
        self.table = np.array([places.of(text) for _, text in recipes])

    def search(self, question: str, best: int = 3) -> list[tuple[str, float]]:
        near = self.table @ self.places.of(question)
        return [(self.recipes[i][0], float(near[i])) for i in np.argsort(-near, kind="stable")[:best]]
```

```python
def search(self, question: str, best: int = 3) -> list[tuple[str, float]]:
    near = self.table @ self.places.of(question)
    return [(self.recipes[i][0], float(near[i])) for i in np.argsort(-near, kind="stable")[:best]]
```

| File | What is in it |
| --- | --- |
| [recipes.py](recipes.py) | Finding a recipe by meaning: words that live among the same neighbours get neighbouring places on a map. |
| [demo.py](demo.py) | Follows one question into a kitchen where no recipe contains its words. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_recipes.py](test_recipes.py) | Tests of the kitchen. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using two different maps | The question and the recipes have to go through the same model. Otherwise, their places cannot be compared. |
| Working out all the places again for each question | The places of the recipes stay the same. Save them. |
| Relying on it for names and numbers | An article number has no meaning. There, the old search for words is better. |

## When to use it, and when not

- **Yes:** When people ask in their own words, and do not know those of the text
- **No:** For exact names, numbers and codes, and when a small word such as without decides everything

## Try it yourself

1. There are 18 recipes with 24 numbers each. How many multiplications does one search take?

   <details><summary>Answer</summary>

   432.

   </details>

2. Why does the word the hardly count?

   <details><summary>Answer</summary>

   It is found in very many sentences, so it says little about the meaning.

   </details>

3. What happens with a question that contains only unknown words?

   <details><summary>Answer</summary>

   It has no place on the map. All recipes are equally far away, and the result means nothing.

   </details>

## Sources

- Harris, *Distributional Structure*, 1954; Levy and Goldberg, *Neural Word Embedding as Implicit Matrix Factorization*, 2014.

## The same, written in another way

- 04-embedding-search-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
