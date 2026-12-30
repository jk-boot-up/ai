# Word Embeddings

**You shall know a word by the company it keeps. Then words become points, and you can even calculate with them.**

![animals, food and towns, each in their own corner](docs/images/words-become-points.svg)

For a counting machine, "dog" and "cat" are as different as "dog" and "Tuesday". It does not know that some words are related.

But related words have the same neighbours. If you count those and press the counts into a few numbers, each word becomes a point, and words with a similar meaning lie close together. Nobody has explained any of them.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **embedding** | a word as a point: a short list of numbers |
| **context** | the neighbours of a word |
| **co-occurrence** | how often two words meet |
| **PPMI** | how much more often than by chance they meet |
| **singular value decomposition** | presses a large table into a few numbers |
| **analogy** | man is to woman as king is to what? |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to count n words, k neighbours | O(n · k) | O(n · k) | O(n · k) |
| Pressing v words into d numbers | O(v² · d) for the best d | O(v³) for all | O(v³) |
| Space | O(v · d) at the end | O(pairs that meet) | O(v²) |

## The code

From [words.py](words.py):

```python
class Words:
    """Counts the neighbours of every word, keeps what is surprising, and presses it into a few numbers."""

    def __init__(self, sentences: list[list[str]], near: int = 3, numbers: int = 12) -> None:
        self.words = sorted({w for s in sentences for w in s})
        self.place = {w: i for i, w in enumerate(self.words)}
        self.counts = np.zeros((len(self.words), len(self.words)))
        for s in sentences:
            ids = [self.place[w] for w in s]
            for i, a in enumerate(ids):
                for b in ids[max(0, i - near) : i] + ids[i + 1 : i + 1 + near]:
                    self.counts[a, b] += 1
        self.surprise = self.surprising(self.counts)
        u, s, _ = np.linalg.svd(self.surprise)
        points = u[:, :numbers] * np.sqrt(s[:numbers])
        self.points = points / (np.linalg.norm(points, axis=1, keepdims=True) + 1e-12)

    @staticmethod
    def surprising(counts: np.ndarray) -> np.ndarray:
        """How much more often do two words meet than by chance? Everything that is not more often becomes 0."""
        total = counts.sum()
        by_chance = counts.sum(axis=1, keepdims=True) * counts.sum(axis=0, keepdims=True) / total
        with np.errstate(divide="ignore"):
            return np.maximum(np.log(counts / by_chance), 0)

    def __getitem__(self, word: str) -> np.ndarray:
        return self.points[self.place[word]]

    def alike(self, a: str, b: str) -> float:
        return float(self[a] @ self[b])

    def nearest(self, point: np.ndarray, how_many: int = 4, without: tuple[str, ...] = ()) -> list[tuple[str, float]]:
        scores = self.points @ point / (np.linalg.norm(point) + 1e-12)
        order = [i for i in np.argsort(-scores) if self.words[i] not in without]
        return [(self.words[i], float(scores[i])) for i in order[:how_many]]

    def is_to(self, a: str, b: str, c: str) -> list[tuple[str, float]]:
        """a is to b as c is to what?"""
        return self.nearest(self[b] - self[a] + self[c], 3, (a, b, c))
```

| File | What is in it |
| --- | --- |
| [words.py](words.py) | Words as points: words with the same neighbours lie close together. Counted, not learned. |
| [demo.py](demo.py) | Follows a stranger who does not know any word, and finds out from the neighbours which ones belong together. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_words.py](test_words.py) | Tests of the points. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using the plain counts | Then "the" is everybody's best friend. Count what is surprising. |
| Forgetting to make all points equally long | Then frequent words are close to everything |
| Believing that close means the same | Good and bad have the same neighbours, too |

## When to use it, and when not

- **Yes:** To find related words without a dictionary
- **No:** Words with several meanings: the bank of a river and the bank with money get only one point

## Try it yourself

1. Which words are the neighbours of "cat" in "my cat is hungry", up to two steps away?

   <details><summary>Answer</summary>

   my, is, hungry.

   </details>

2. Two words meet exactly as often as by chance. What is their surprise?

   <details><summary>Answer</summary>

   ln(1) = 0.

   </details>

3. How do you calculate "man is to woman as king is to ..."?

   <details><summary>Answer</summary>

   woman - man + king, and then look for the closest word.

   </details>

## Sources

- Firth, 1957: "You shall know a word by the company it keeps"; Church and Hanks, 1990; Levy and Goldberg, 2014.

## The same, written in another way

- [03-word-embeddings-v2](../03-word-embeddings-v2): with the usual library

---

Words and sequences. [All projects](../../index.md)
