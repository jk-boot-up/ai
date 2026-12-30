# Model Selection with scikit-learn

**Four consultants, three ways to search, and the question that is worth more than all of them.**

![many begin, and few go on](docs/images/the-knockout-cup.svg)

The library holds the exams, tries out settings and picks the best. You only have to decide where it should look, and how much work it may do.

It turns out that throwing darts is as good as checking every corner, and that a knockout cup is far cheaper. And that often the best thing to do is something quite different: collect more examples.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 25 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **grid search** | trying every combination on a grid |
| **random search** | trying combinations at random |
| **successive halving** | many candidates with little data; only the best third goes on with more data |
| **hyperparameter** | a setting that is chosen before learning |
| **learning curve** | how good the model gets with more examples |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Trainings, grid with v values for s settings, k piles | O(vˢ · k) | O(vˢ · k) | O(vˢ · k): explodes with every new setting |
| Trainings, random, t darts | O(t · k) | O(t · k) | O(t · k) |
| Trainings, knockout, c candidates | about O(k · log c) full ones | the same | the same; a slow starter may be thrown out too early |
| Space | O(results) | O(results) | O(results) |

## The code

From [choose.py](choose.py):

```python
def candidates() -> dict:
    """Four quite different models."""
    return {
        "logistic regression": make_pipeline(StandardScaler(), LogisticRegression()),
        "nearest neighbours": make_pipeline(StandardScaler(), KNeighborsClassifier(9)),
        "forest": RandomForestClassifier(100, random_state=0),
        "support vectors": make_pipeline(StandardScaler(), SVC()),
    }
```

```python
def marks(model, X: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """The average of ten exams, and how much they vary."""
    m = cross_val_score(model, X, y, cv=10)
    return float(m.mean()), float(m.std())
```

```python
def searches(seed: int = 0) -> dict:
    """Three ways to look for good settings of the support vectors."""
    model = candidates()["support vectors"]
    free = {"svc__C": loguniform(0.01, 1000), "svc__gamma": loguniform(0.0001, 10)}
    return {
        "every corner": GridSearchCV(model, {"svc__C": np.logspace(-2, 3, 8), "svc__gamma": np.logspace(-4, 1, 8)}, cv=5),
        "random darts": RandomizedSearchCV(model, free, n_iter=20, cv=5, random_state=seed),
        "a knockout cup": HalvingRandomSearchCV(model, free, n_candidates=27, factor=3, min_resources=50, cv=5, random_state=seed),
    }
```

```python
def work(search, rows: int) -> float:
    """How many full trainings the search cost, if a training with fewer rows counts less."""
    if not hasattr(search, "n_resources_"):
        return len(search.cv_results_["params"])
    return sum(n * r for n, r in zip(search.n_candidates_, search.n_resources_, strict=True)) / rows
```

```python
def around(search, X: np.ndarray, y: np.ndarray) -> float:
    """The exam around the whole search."""
    return float(cross_val_score(clone(search), X, y, cv=5).mean())
```

| File | What is in it |
| --- | --- |
| [choose.py](choose.py) | Choosing with scikit-learn: grid, random search and successive halving, and an exam around the search. |
| [demo.py](demo.py) | Follows the owner of a restaurant who has four consultants and no idea whom to believe. |
| [test_choose.py](test_choose.py) | Tests of the searches. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A grid in equal steps | Settings such as C work in factors of ten. Search in powers. |
| Searching for days for half a percent | Look at the mistakes, find better columns, or collect more examples |
| Preparing the data outside of the search | Put the whole recipe into the search |

## When to use it, and when not

- **Yes:** Random darts as a first way to search
- **Yes:** The knockout cup when one training takes long
- **No:** A grid with more than two or three settings

## Try it yourself

1. Three settings with ten values each, five piles. How many trainings?

   <details><summary>Answer</summary>

   5,000.

   </details>

2. Why can darts be better than a grid?

   <details><summary>Answer</summary>

   If only one setting matters, eight grid lines test only eight values of it, but twenty darts test twenty.

   </details>

3. When is the knockout cup unfair?

   <details><summary>Answer</summary>

   When a candidate is only good with a lot of data. It goes out in the first round.

   </details>

## Sources

- Bergstra and Bengio, *Random Search for Hyper-Parameter Optimization*, 2012; Jamieson and Talwalkar, 2016, for the knockout.
- The guests are made up.

## The same, written in another way

- [20-model-selection-v1](../20-model-selection-v1): by hand

---

Machine learning. [All projects](../../index.md)
