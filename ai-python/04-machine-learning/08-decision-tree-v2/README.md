# Decision Tree with scikit-learn

**Not warm or cold, but 12.1 degrees: a tree that finds its own borders, and is cut back until it makes sense.**

![four questions, five leaves](docs/images/a-tree-that-you-can-read.svg)

Real measurements are numbers and not words. So the tree has to find out by itself where warm begins: it tries every possible border and takes the best.

Then comes the gardener. A full tree with 115 leaves knows every old day by heart. Cut back to five leaves, it is right more often, and you can read it in ten seconds.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **threshold** | the border between left and right, such as 12.1 degrees |
| **Gini impurity** | how mixed a group is: 0 if all are the same, one half if it is fifty to fifty |
| **cost-complexity pruning** | every leaf costs something, so that only useful ones stay |
| **feature importance** | how much each column has helped to clear up |
| **variance** | how much the model changes when the examples change |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to grow, n rows and k columns | O(k · n log n) | O(k · n log n) for each level | O(k · n²) if each cut takes off one row |
| Time for one answer | O(1) | O(log n) | O(n) for a very lopsided tree |
| Space | O(leaves) | O(leaves) | O(n) |
| Quality | cut back: 88% on new days | full: 80% | full, with only 60 days: 63% |

## The code

From [tree.py](tree.py):

```python
def best_cut(values: np.ndarray, answers: np.ndarray) -> tuple[float, float]:
    """The best place to cut one column, with the Gini measure, in one pass over the sorted values. O(n log n)."""
    order = np.argsort(values, kind="stable")
    v, a = values[order], answers[order].astype(float)
    n, left = np.arange(1, len(v)), np.cumsum(a)[:-1]
    right, m = a.sum() - left, len(v) - n
    mixed = (2 * left * (n - left) / n + 2 * right * (m - right) / m) / len(v)
    mixed[v[1:] == v[:-1]] = np.inf
    i = int(np.argmin(mixed))
    return float((v[i] + v[i + 1]) / 2), float(mixed[i])
```

```python
def cut_back(X: np.ndarray, y: np.ndarray) -> GridSearchCV:
    """Grows a full tree, and tries different prices for each leaf (cost-complexity pruning) with five exams."""
    prices = np.unique(DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(X, y).ccp_alphas.clip(0))
    chosen = prices[np.linspace(0, len(prices) - 2, min(30, len(prices) - 1)).astype(int)]
    return GridSearchCV(DecisionTreeClassifier(random_state=0), {"ccp_alpha": chosen}, cv=5).fit(X, y)
```

```python
def as_text(tree: DecisionTreeClassifier) -> list[str]:
    return export_text(tree, feature_names=COLUMNS, decimals=1).replace("|---", "-").replace("|  ", " ").splitlines()
```

| File | What is in it |
| --- | --- |
| [tree.py](tree.py) | Decision trees with scikit-learn: questions about numbers, cutting back, and reading the tree. |
| [demo.py](demo.py) | Follows the tennis players again, now with a thermometer, a wind gauge and a rain gauge. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_tree.py](test_tree.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving the tree to grow, because 100% looks so good | Set `max_depth`, `min_samples_leaf` or `ccp_alpha` |
| Reading the importance as a cause | It says what this tree has used. A twin column can take the credit. |
| Scaling the columns first | Not needed: a tree only asks whether something is above or below a border |

## When to use it, and when not

- **Yes:** A decision that has to be explained
- **Yes:** Columns with different units and strange scales
- **No:** When a single tree is too nervous: take a forest

## Try it yourself

1. The rule behind the data says 12 degrees, wind 25, and rain 1. What did the tree find?

   <details><summary>Answer</summary>

   12.1 degrees, wind 24.6 and rain 1.1: very close.

   </details>

2. Why is 90% the best possible mark here?

   <details><summary>Answer</summary>

   One day in ten is a surprise that nothing explains.

   </details>

3. Why does the tree ask about the temperature twice?

   <details><summary>Answer</summary>

   It must be neither too cold nor too hot, and a single question can only cut at one place.

   </details>

## Sources

- Breiman, Friedman, Olshen and Stone, *Classification and Regression Trees*, 1984.
- The days are made up.

## The same, written in another way

- [08-decision-tree-v1](../08-decision-tree-v1): by hand

---

Machine learning. [All projects](../../index.md)
