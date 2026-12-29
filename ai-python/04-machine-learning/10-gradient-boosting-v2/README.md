# Gradient Boosting with scikit-learn

**A broken rain gauge, a team that goes home by itself, and an answer that says between 110 and 189 bicycles.**

![not one number, but a range](docs/images/how-many-must-be-ready.svg)

The library's helpers are trees with several questions, and they are quick: they sort all values into a few hundred boxes first. They stop by themselves when nothing gets better, and they do not mind if a value is missing.

And they can answer the question that a boss really asks. Not "how many bicycles?", but "how many must I have ready to be on the safe side?"

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **histogram trees** | all values are first sorted into at most 255 boxes, so that far fewer borders must be tried |
| **early stopping** | no more trees once a part that was kept aside stops getting better |
| **missing value** | a hole in the table, written as NaN |
| **quantile** | the 0.9 quantile is the number that is not exceeded on 90% of the days |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, h trees, n rows, k columns | O(k · n) and an early stop | O(h · k · n) | O(h · k · n) |
| Time for one answer | O(h) | O(h · depth) | O(h · leaves) |
| Space | O(k · n) small boxes | the same | the same, plus the trees |

## The code

From [boost.py](boost.py):

```python
def boosting(**options) -> HistGradientBoostingRegressor:
    """Stops by itself when a part of the data, kept aside, no longer gets better."""
    return HistGradientBoostingRegressor(**{"max_iter": 1000, "learning_rate": 0.05, "early_stopping": True, "random_state": 0, **options})
```

```python
def rivals() -> dict:
    forest = RandomForestRegressor(100, min_samples_leaf=3, random_state=0)
    return {"a straight line": LinearRegression(), "a forest of 100 trees": forest, "boosting": boosting()}
```

```python
def between(X: np.ndarray, y: np.ndarray, low: float = 0.1, high: float = 0.9) -> tuple:
    """Two models that answer with a low and a high number, so that most days lie in between. Small trees keep them from being too sure."""
    return tuple(boosting(loss="quantile", quantile=q, max_leaf_nodes=4, min_samples_leaf=40).fit(X, y) for q in (low, high))
```

```python
def filled(X: np.ndarray) -> np.ndarray:
    """The straight line cannot stand holes: put the usual rain into them."""
    return np.where(np.isnan(X), np.nanmean(X, axis=0), X)
```

| File | What is in it |
| --- | --- |
| [boost.py](boost.py) | Boosting with scikit-learn's quick histogram trees: early stopping, missing values, and an answer with a range. |
| [demo.py](demo.py) | Follows the bicycle rental again, now with a broken rain gauge and a boss who wants to be on the safe side. |
| [test_boost.py](test_boost.py) | Tests of the library form. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Filling holes with zero | Zero rain is something different from unknown rain. Leave the hole in. |
| Believing in "80% in between" | Count it on new days. With large trees it was only 70% here, with small ones 78%. |
| Guessing the number of trees | Allow many, and let it stop by itself |

## When to use it, and when not

- **Yes:** Large tables with holes, where quality counts
- **Yes:** When you need a range and not only one number
- **No:** Values far outside of what was seen, such as a day with 45 degrees

## Try it yourself

1. The boss hates it when there are too few bicycles. Which number should she use?

   <details><summary>Answer</summary>

   The high one: on about nine of ten days it is enough.

   </details>

2. Why is the answer for unknown rain, 149, closer to the dry one, 178?

   <details><summary>Answer</summary>

   On most days there is little rain. Unknown is a mixture of all days.

   </details>

3. The low number for a cold day is -1. What would you do?

   <details><summary>Answer</summary>

   Cut it off at zero. A tree does not know that fewer than none is impossible.

   </details>

## Sources

- Ke and others, *LightGBM*, 2017, is the model for the library's quick trees.
- The bicycles are made up.

## The same, written in another way

- [10-gradient-boosting-v1](../10-gradient-boosting-v1): by hand

---

Machine learning. [All projects](../../index.md)
