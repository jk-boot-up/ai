# Nearest Neighbours

**Which fruit is this? Ask the five known fruits that are most like it.**

![three peaches, two mangoes](docs/images/ask-the-neighbours.svg)

This is the simplest idea in all of machine learning: things that are alike belong together. To name something new, find the most similar examples that you already know, and let them vote.

There is no learning at all. The examples are the model. That makes it easy to understand and easy to extend, and it moves all the work to the moment when a question is asked. Searching by meaning, which today's AI systems use all the time, is the very same idea with better numbers.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **k** | how many neighbours are asked |
| **neighbour** | a known example that is close to the new one |
| **distance** | how different two examples are, as one number |
| **scaling** | bringing all columns to the same range, so that each has a say |
| **lazy learning** | nothing happens beforehand, everything when a question comes |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n examples | O(1) | O(1) | O(1): only store them |
| Time for one answer, c columns | O(n · c) | O(n · c) | O(n · c) |
| Space | O(n · c) | O(n · c) | O(n · c): all examples are kept for ever |
| Quality | alike really means the same kind | a few kinds overlap | useless columns drown the useful ones |

## The code

From [fruit.py](fruit.py):

```python
def nearest(known: list[Known], new: Fruit, k: int) -> list[Known]:
    """The k known fruits that are most like the new one. O(n log k) with a heap; nothing is learned beforehand."""
    return heapq.nsmallest(k, known, key=lambda item: distance(item.fruit, new))
```

```python
def guess(known: list[Known], new: Fruit, k: int = 5) -> str:
    """The most common name among the k nearest. If two names are equally common, the nearer one wins."""
    names = [item.name for item in nearest(known, new, k)]
    counts = Counter(names)
    return max(counts, key=lambda name: (counts[name], -names.index(name)))
```

```python
@dataclass(frozen=True)
class Scale:
    """Brings every column to the range from 0 to 1, so that grams do not drown everything else."""

    low: Fruit
    high: Fruit

    @classmethod
    def of(cls, known: list[Known]) -> Scale:
        columns = list(zip(*(item.fruit for item in known), strict=True))
        return cls(tuple(map(min, columns)), tuple(map(max, columns)))

    def apply(self, fruit: Fruit) -> Fruit:
        return tuple((v - a) / (b - a) if b > a else 0.0 for v, a, b in zip(fruit, self.low, self.high, strict=True))
```

| File | What is in it |
| --- | --- |
| [fruit.py](fruit.py) | Which fruit is this? Look at the most similar ones that are already known. |
| [demo.py](demo.py) | Follows somebody at a market in a foreign country, with a strange fruit in the hand. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_fruit.py](test_fruit.py) | Tests of the neighbours, the vote and the scale. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Mixing grams and points from 0 to 10 without scaling | The column with the largest numbers decides alone. Bring all to one range. |
| Asking only one neighbour | One odd fruit is enough for a wrong answer. Ask several. |
| Asking nearly everybody | Then the most common kind always wins |
| An even number of neighbours with two kinds | The vote can end in a draw. Decide beforehand what happens then. |

## When to use it, and when not

- **Yes:** Few examples, and a clear idea of what alike means
- **Yes:** Kinds that change often: just add or remove examples
- **No:** Millions of examples and answers needed at once, without a clever index
- **No:** Hundreds of columns that mostly say nothing

## Try it yourself

1. How would you guess a price in place of a name?

   <details><summary>Answer</summary>

   Take the average price of the nearest examples.

   </details>

2. A new kind of fruit arrives. What has to be trained again?

   <details><summary>Answer</summary>

   Nothing. Add some examples, and it works at once.

   </details>

3. The strange fruit was called a peach by three to two. What would you say to the buyer?

   <details><summary>Answer</summary>

   Probably a peach, but not surely: 60% of the votes.

   </details>

## Sources

- Fix and Hodges, 1951; Cover and Hart, *Nearest Neighbor Pattern Classification*, 1967.
- The market is made up.

## The same, written in another way

- [06-nearest-neighbours-v2](../06-nearest-neighbours-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
