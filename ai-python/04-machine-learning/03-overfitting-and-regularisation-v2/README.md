# Overfitting and Regularisation with scikit-learn

**Thirty facts about each customer, and only three matter. Two kinds of price deal with the rest in different ways.**

![facts that are still in use](docs/images/the-lasso-clears-up.svg)

Too many bends are one way to overfit. Too many columns are the other, and it is far more common in real work: a table with thirty facts about fifty customers.

Two famous remedies differ in how they charge for the numbers. Ridge makes all of them smaller. The lasso throws many of them away completely, so that it also tells you what matters.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **ridge** | the price is the sum of the squared numbers: all become smaller, none becomes zero |
| **lasso** | the price is the sum of the plain sizes: many become exactly zero |
| **alpha** | how high the price is |
| **feature selection** | finding out which columns matter |
| **StandardScaler** | brings every column to the same scale, so that the price is fair |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n rows and k columns | ridge: O(n · k²) | lasso: O(n · k) for each round | times the number of prices and of exams |
| Space | O(n · k) | O(n · k) | O(n · k) |
| Quality | few columns matter: the lasso | all matter a little: ridge | nothing matters: both say the average |

## The code

From [curves.py](curves.py):

```python
def curve(kind: str, degree: int = 11) -> Pipeline:
    """Powers of x, brought to one scale, then a line with no price ("none"), ridge or lasso."""
    last = {"none": LinearRegression(), "ridge": RidgeCV(PRICES, cv=5), "lasso": LassoCV(alphas=PRICES, cv=5, max_iter=50_000)}[kind]
    return make_pipeline(PolynomialFeatures(degree, include_bias=False), StandardScaler(), last)
```

```python
def line(kind: str) -> Pipeline:
    last = {"none": LinearRegression(), "ridge": RidgeCV(PRICES * 100, cv=5), "lasso": LassoCV(alphas=PRICES, cv=5)}[kind]
    return make_pipeline(StandardScaler(), last)
```

```python
def shopping(n: int, seed: int) -> tuple[np.ndarray, np.ndarray, list[str]]:
    """What a customer spends: 30 facts are known about each one, but only three of them matter."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, 30))
    names = ["income", "children", "distance", *[f"useless {i}" for i in range(1, 28)]]
    return X, 100 + 20 * X[:, 0] + 12 * X[:, 1] - 8 * X[:, 2] + rng.normal(0, 15, n), names
```

```python
def mistake(model: Pipeline, X: np.ndarray, y: np.ndarray) -> float:
    return float(np.sqrt(((model.predict(X) - y) ** 2).mean()))
```

| File | What is in it |
| --- | --- |
| [curves.py](curves.py) | Ridge and lasso from scikit-learn, with the price chosen by five exams. |
| [demo.py](demo.py) | Follows a shop that knows thirty facts about each customer, of which only three matter. |
| [test_curves.py](test_curves.py) | Tests of the library form. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| No common scale | Always put the scaler in front, or the unit of a column decides how much it pays |
| Believing that the lasso is always right about what matters | One useless fact came in second here, because fifty customers are few |
| Two columns that say the same | The lasso picks one of them almost by chance |
| Preparing the data outside of the pipeline | Inside, each exam prepares its own data, and nothing leaks |

## When to use it, and when not

- **Yes:** Tables with many columns and few rows
- **Yes:** When you want to know which columns you can stop collecting
- **No:** As a proof that something has no influence: it was only too weak to see

## Try it yourself

1. Take 200 customers in place of 50. What does the lasso find?

   <details><summary>Answer</summary>

   All three true facts, as the strongest ones. The test does just that.

   </details>

2. When would you prefer ridge?

   <details><summary>Answer</summary>

   When many columns each matter a little, or when several say nearly the same.

   </details>

3. Is there something in between?

   <details><summary>Answer</summary>

   Yes, the elastic net: a mixture of both prices.

   </details>

## Sources

- Tibshirani, *Regression Shrinkage and Selection via the Lasso*, 1996.

## The same, written in another way

- [03-overfitting-and-regularisation-v1](../03-overfitting-and-regularisation-v1): by hand

---

Machine learning. [All projects](../../index.md)
