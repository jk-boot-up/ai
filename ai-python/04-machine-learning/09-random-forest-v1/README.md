# Random Forest

**Should you buy this used car? One adviser is nervous. A hundred who have seen different cars are wise.**

![weak alone, strong together](docs/images/a-forest-is-better-than-its-trees.svg)

A single decision tree changes its mind with every few new examples. A forest turns this weakness into a strength: it grows many trees, makes sure that they differ, and lets them vote.

The trick is the word "differ". A hundred advisers who have all read the same newspaper are worth no more than one. So every tree sees other cars, and at every question only a few of the columns.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **ensemble** | many models that decide together |
| **bootstrap sample** | as many examples as there are, drawn with putting back, so that some come twice and others not at all |
| **bagging** | one model for each such sample, and then a vote |
| **out-of-bag** | the examples that a tree has not seen: an exam for free |
| **feature importance** | how much worse it gets when one column is mixed up |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, t trees, n rows | O(t · n log n) | O(t · n log² n) | O(t · n²) |
| Time for one answer | O(t) | O(t · log n) | O(t · n) |
| Space | O(t · n) | O(t · n) | O(t · n): the whole forest is kept |
| Quality | clearly better than one tree | a little better | useless columns everywhere: the few drawn ones say nothing |

More trees never make a forest overfit. They only make it slower. After about a hundred, little changes.

## The code

From [forest.py](forest.py):

```python
@dataclass
class Forest:
    """Each tree gets its own sample of the examples, drawn with putting back, and so sees about 63% of them."""

    size: int = 50
    columns: int = 2
    smallest: int = 1
    seed: int = 0
    trees: list[Tree] = field(default_factory=list)
    votes_outside: np.ndarray | None = None

    def fit(self, X: np.ndarray, y: np.ndarray) -> Forest:
        """O(size * n log n) for each level. Also collects the votes of the trees that have not seen an example."""
        rng, n = np.random.default_rng(self.seed), len(y)
        total, count, self.trees = np.zeros(n), np.zeros(n), []
        for _ in range(self.size):
            drawn = rng.integers(0, n, n)
            tree = Tree(self.columns, self.smallest, rng).fit(X[drawn], y[drawn])
            outside = np.setdiff1d(np.arange(n), drawn)
            total[outside] += tree.chance(X[outside]) > 0.5
            count[outside] += 1
            self.trees.append(tree)
        self.votes_outside = np.divide(total, count, out=np.full(n, np.nan), where=count > 0)
        return self

    def votes(self, X: np.ndarray) -> np.ndarray:
        """The share of trees that say yes."""
        return np.mean([t.chance(X) > 0.5 for t in self.trees], axis=0)

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.votes(X) > 0.5
```

```python
@dataclass
class Tree:
    """A small tree for yes or no with numbers in the columns. Each node looks only at a few columns, drawn by chance."""

    columns: int
    smallest: int
    rng: np.random.Generator
    nodes: list[tuple] = field(default_factory=list)

    def fit(self, X: np.ndarray, y: np.ndarray) -> Tree:
        self.nodes = []
        self._grow(X, y)
        return self

    def _grow(self, X: np.ndarray, y: np.ndarray) -> int:
        me = len(self.nodes)
        self.nodes.append((None, 0.0, 0, 0, y.mean()))
        if len(y) < 2 * self.smallest or y.min() == y.max():
            return me
        best = min((self._cut(X[:, c], y, c) for c in self.rng.choice(X.shape[1], self.columns, replace=False)), key=lambda t: t[0])
        if not np.isfinite(best[0]):
            return me
        _, place, column = best
        left = X[:, column] <= place
        self.nodes[me] = (column, place, self._grow(X[left], y[left]), self._grow(X[~left], y[~left]), y.mean())
        return me

    def _cut(self, values: np.ndarray, y: np.ndarray, column: int) -> tuple[float, float, int]:
        """The border that leaves both groups least mixed (Gini). O(n log n)."""
        order = np.argsort(values, kind="stable")
        v, a = values[order], y[order].astype(float)
        n, yes = np.arange(1, len(v)), np.cumsum(a)[:-1]
        m, rest = len(v) - n, a.sum() - yes
        mixed = yes * (n - yes) / n + rest * (m - rest) / m
        mixed[(v[1:] == v[:-1]) | (n < self.smallest) | (m < self.smallest)] = np.inf
        i = int(np.argmin(mixed)) if len(mixed) else 0
        return (float(mixed[i]), float((v[i] + v[i + 1]) / 2), column) if len(mixed) else (np.inf, 0.0, column)

    def chance(self, X: np.ndarray) -> np.ndarray:
        out = np.empty(len(X))
        for i, row in enumerate(X):
            node = self.nodes[0]
            while node[0] is not None:
                node = self.nodes[node[2] if row[node[0]] <= node[1] else node[3]]
            out[i] = node[4]
        return out
```

| File | What is in it |
| --- | --- |
| [forest.py](forest.py) | Asking a crowd of advisers: many trees, each grown from other examples, vote. |
| [demo.py](demo.py) | Follows somebody who has to decide whether to buy a used car, and asks a crowd of advisers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_forest.py](test_forest.py) | Tests of the trees, the drawing and the vote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| All trees see the same | Draw the examples and the columns by chance |
| Hoping that more trees repair bad columns | A crowd of blind people does not see either |
| Reading a vote of 28% as an exact chance | It says how much the trees agree. That is a good hint, but not a measured chance. |

## When to use it, and when not

- **Yes:** Tables of any kind, as a strong model that needs hardly any settings
- **No:** When the decision must be explained in one sentence: take one small tree
- **No:** When the answer may lie outside of everything seen: trees cannot continue a line

## Try it yourself

1. Three advisers are right in 65% of the cases, independently. How often is the majority right?

   <details><summary>Answer</summary>

   About 72%.

   </details>

2. What if each adviser is right in only 40%?

   <details><summary>Answer</summary>

   Then a larger crowd is even more often wrong. The crowd makes strong what is there.

   </details>

3. Why does each tree see only about 63% of the cars?

   <details><summary>Answer</summary>

   With 300 draws, the chance that a car is never drawn is about 37%.

   </details>

## Sources

- Breiman, *Random Forests*, 2001.
- Condorcet, 1785, worked out how often a majority is right.
- The cars are made up.

## The same, written in another way

- [09-random-forest-v2](../09-random-forest-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
