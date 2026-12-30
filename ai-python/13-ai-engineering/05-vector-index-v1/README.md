# Vector Index

**In a large library, you do not walk past every book. You go to the right shelf. A search by meaning can do that, too.**

> **Needs a bigger machine.** A million places with 32 numbers need 128 MB. A real model often gives 1,000 numbers or more: then the same million needs 4 GB, and it is better to have 16 GB of memory, or to shorten the numbers.

![992 drawers stay closed](docs/images/open-only-the-nearest.svg)

A search by meaning compares the question with every text. With a few recipes, that is no problem. With a million texts, it is a lot of work for each single question.

Here, you sort a million places into a thousand drawers, and open only a few of them. That is more than a hundred times less work, but now and then, a neighbour is missed. You see how to find a good balance.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 12 seconds and about 540 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **vector index** | an order that makes searching among many places quick |
| **approximate nearest neighbour** | nearly always the nearest, but without a guarantee |
| **inverted file index** | the drawers: for each centre, a list of who belongs to it |
| **recall** | what share of the true neighbours was found |
| **k-means** | a way of finding good centres for the drawers |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a question, n places, c drawers, p opened, d numbers | O((c + n · p / c) · d) | the same | O(n · d), if everything lies in one drawer |
| Time to sort them in | O(n · c · d) | O(n · c · d) | O(n · c · d) |
| Space | O(n · d) | O(n · d) | O(n · d) |

The million places are made by the program, in crowds, as they are typical of real texts.

## The code

From [drawers.py](drawers.py):

```python
def many(n: int, kinds: int = 3000, size: int = 32, spread: float = 0.6, seed: int = 0, world: int = 0) -> np.ndarray:
    """Places on a map, as a model would give them: in crowds, not evenly spread. The same `world` has the same crowds."""
    centres = np.random.default_rng(world).normal(size=(kinds, size)).astype(np.float32)
    rng = np.random.default_rng(seed + 1000)
    x = centres[rng.integers(kinds, size=n)]
    x += spread * rng.standard_normal((n, size), dtype=np.float32)
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    return x
```

```python
def look_at_all(x: np.ndarray, question: np.ndarray, best: int = 10) -> np.ndarray:
    """The honest way: compare the question with every single one."""
    near = x @ question
    top = np.argpartition(-near, best)[:best]
    return top[np.argsort(-near[top], kind="stable")]
```

```python
def nearest(x: np.ndarray, centres: np.ndarray, at_once: int = 50_000) -> np.ndarray:
    """The nearest centre for each, in portions, so that the memory is enough."""
    return np.concatenate([(x[i:i + at_once] @ centres.T).argmax(1) for i in range(0, len(x), at_once)])
```

```python
class Drawers:
    """Sorts everything into drawers once. After that, a question opens only the nearest ones."""

    def __init__(self, x: np.ndarray, drawers: int = 1000, sample: int = 30_000, rounds: int = 8, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        few = x[rng.choice(len(x), min(sample, len(x)), replace=False)]           # a sample is enough to find good drawers
        self.centres = few[rng.choice(len(few), drawers, replace=False)].copy()
        for _ in range(rounds):
            mine = nearest(few, self.centres)
            for d in range(drawers):
                if (there := few[mine == d]).size:
                    self.centres[d] = there.mean(0) / np.linalg.norm(there.mean(0))
        self.x = x
        self._sort(nearest(x, self.centres))

    def _sort(self, mine: np.ndarray) -> None:
        self.mine, self.order = mine, np.argsort(mine, kind="stable")
        self.start = np.searchsorted(mine[self.order], np.arange(len(self.centres) + 1))

    def sizes(self) -> np.ndarray:
        return np.diff(self.start)

    def search(self, question: np.ndarray, open_: int = 8, best: int = 10) -> tuple[np.ndarray, int]:
        """Opens the nearest drawers only. Also says how many places it has looked at."""
        which = np.argsort(-(self.centres @ question), kind="stable")[:open_]
        inside = np.concatenate([self.order[self.start[d]:self.start[d + 1]] for d in which])
        near = self.x[inside] @ question
        return inside[np.argsort(-near, kind="stable")[:best]], len(inside) + len(self.centres)

    def add(self, more: np.ndarray) -> None:
        """New ones go into the nearest drawer. The drawers themselves stay as they are."""
        self.x = np.concatenate([self.x, more])
        self._sort(np.concatenate([self.mine, nearest(more, self.centres)]))
```

```python
def sizes(self) -> np.ndarray:
    return np.diff(self.start)
```

```python
def search(self, question: np.ndarray, open_: int = 8, best: int = 10) -> tuple[np.ndarray, int]:
    """Opens the nearest drawers only. Also says how many places it has looked at."""
    which = np.argsort(-(self.centres @ question), kind="stable")[:open_]
    inside = np.concatenate([self.order[self.start[d]:self.start[d + 1]] for d in which])
    near = self.x[inside] @ question
    return inside[np.argsort(-near, kind="stable")[:best]], len(inside) + len(self.centres)
```

```python
def add(self, more: np.ndarray) -> None:
    """New ones go into the nearest drawer. The drawers themselves stay as they are."""
    self.x = np.concatenate([self.x, more])
    self._sort(np.concatenate([self.mine, nearest(more, self.centres)]))
```

```python
def compare(index: Drawers, questions: np.ndarray, truth: list[np.ndarray], open_: int) -> tuple[float, float]:
    """How many of the ten true neighbours were found, and what share of everything was looked at."""
    found, looked = 0, 0
    for q, t in zip(questions, truth, strict=True):
        got, n = index.search(q, open_, len(t))
        found += len(set(got.tolist()) & set(t.tolist()))
        looked += n
    return found / sum(map(len, truth)), looked / len(questions) / len(index.x)
```

| File | What is in it |
| --- | --- |
| [drawers.py](drawers.py) | Finding the nearest among a million, by opening only a few drawers. |
| [demo.py](demo.py) | Follows one question to a million places, and into eight drawers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_drawers.py](test_drawers.py) | Tests of the drawers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Never measuring what is missed | Compare with the honest search now and then. Otherwise, nobody notices it. |
| Using it for a few thousand texts | Looking at all of them is quick enough there, and always right |
| Never sorting anew | If the texts change, the old drawers no longer fit |

## When to use it, and when not

- **Yes:** From about a hundred thousand texts upwards, and with many questions
- **No:** If not a single hit may be missed, for example when looking for evidence

## Try it yourself

1. There are a million places in 1,000 drawers. How many do you look at with 5 open drawers?

   <details><summary>Answer</summary>

   About 5,000, and the 1,000 centres as well.

   </details>

2. What happens if you open all the drawers?

   <details><summary>Answer</summary>

   The result is exact, but it takes a little longer than without any drawers.

   </details>

3. Why can the nearest neighbour lie in a different drawer?

   <details><summary>Answer</summary>

   The question may lie close to the edge. Its neighbour is then just on the other side.

   </details>

## Sources

- Sivic and Zisserman, *Video Google*, 2003; Jégou and others, *Product Quantization for Nearest Neighbor Search*, 2011.

## The same, written in another way

- 05-vector-index-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
