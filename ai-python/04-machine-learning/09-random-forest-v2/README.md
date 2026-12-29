# Random Forest with scikit-learn

**From which grower is this bottle? A hundred trees taste thirteen measurements and vote.**

![without choosing any settings](docs/images/one-tree-against-a-hundred.svg)

A laboratory has measured 178 bottles from three growers. One tree is right with 88% of them, a forest with 97%, and nobody had to choose any settings.

The project also shows how steady a forest is when only the luck changes, how it examines itself, and how to ask it which measurements really matter.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 16 seconds and about 110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **`n_estimators`** | how many trees there are |
| **`oob_score`** | the free exam: each bottle is judged by the trees that have not seen it |
| **permutation importance** | how much worse the marks get when one column is mixed up |
| **impurity importance** | how much a column has helped while the trees were growing; it can flatter columns with many different values |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, t trees, n rows, k columns | O(t · √k · n log n) | O(t · √k · n log² n) | O(t · √k · n²) |
| Time for one answer | O(t) | O(t · log n) | O(t · n) |
| Space | O(t · n) | O(t · n) | O(t · n) |

## The code

From [forest.py](forest.py):

```python
def forest(trees: int = 100, seed: int = 0, **options) -> RandomForestClassifier:
    return RandomForestClassifier(trees, random_state=seed, **options)
```

```python
def spread(model_of_seed, X: np.ndarray, y: np.ndarray, seeds: int = 3) -> tuple[float, float, float]:
    """The average, the worst and the best mark when only the random numbers change."""
    marks = [cross_val_score(model_of_seed(s), X, y, cv=5).mean() for s in range(seeds)]
    return float(np.mean(marks)), float(min(marks)), float(max(marks))
```

```python
def importance(model: RandomForestClassifier, X: np.ndarray, y: np.ndarray, names: list[str], n: int = 4) -> list[tuple[str, float]]:
    """Mixes up one column after the other, and sees how much worse the forest gets. Use examples that it has not learned from."""
    result = permutation_importance(model, X, y, n_repeats=10, random_state=0)
    order = np.argsort(-result.importances_mean)[:n]
    return [(names[i], float(result.importances_mean[i])) for i in order]
```

```python
def with_noise(X: np.ndarray, seed: int = 0) -> np.ndarray:
    """Adds one column with a different random number in every row, and one with only yes or no."""
    rng = np.random.default_rng(seed)
    return np.column_stack([X, rng.random(len(X)), rng.integers(0, 2, len(X))])
```

| File | What is in it |
| --- | --- |
| [forest.py](forest.py) | Random forests with scikit-learn, on real measurements, with an honest look at what matters. |
| [demo.py](demo.py) | Follows a wine merchant who wants to know from which grower a bottle comes. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_forest.py](test_forest.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reading `feature_importances_` as the truth | It is measured on known examples. Mix up columns on new examples in place of that. |
| Two columns that say the same | Mixing up one of them hurts little, because the other steps in. Look at such columns together. |
| Hundreds of full trees for millions of rows | Set `max_samples` or `min_samples_leaf`, or the forest fills the memory |

## When to use it, and when not

- **Yes:** A first strong model for any table
- **Yes:** Finding out which columns are worth measuring
- **No:** Answers in a thousandth of a second on a tiny device

## Try it yourself

1. Why is a mark of 100% on 54 bottles no proof that the forest is perfect?

   <details><summary>Answer</summary>

   The exam is small. The cross-validation over all bottles says 97%.

   </details>

2. The laboratory wants to save money and measure only three things. Which?

   <details><summary>Answer</summary>

   Color intensity and proline first, then one of the others. Test it with a forest that only sees these three.

   </details>

3. What happens with 1,000 trees?

   <details><summary>Answer</summary>

   The marks stay the same, and it takes ten times as long.

   </details>

## Sources

- The wines come with scikit-learn: *Wine* data set by Aeberhard and Forina, 1991, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [09-random-forest-v1](../09-random-forest-v1): by hand

---

Machine learning. [All projects](../../index.md)
