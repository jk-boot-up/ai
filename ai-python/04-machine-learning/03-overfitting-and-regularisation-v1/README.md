# Overfitting and Regularisation

**A curve that hits every point can be the worst one. A small price on large numbers keeps it calm.**

![the same nine bends, but calm](docs/images/large-numbers-cost-something.svg)

A model that is too simple misses the point. A model that is too flexible learns every little accident by heart, like a student who memorises the answers and fails when the question changes. The first is called underfitting, the other overfitting.

This project bends a curve through twelve temperatures, lets it go wild, and then calms it down with one small idea: large numbers cost something. The same idea, under the name weight decay, is used when the largest language models are trained.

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
| **degree** | how many bends the curve may have |
| **underfitting** | too simple: wrong on known and on new points |
| **overfitting** | too flexible: perfect on known points, bad on new ones |
| **regularisation** | anything that keeps a model from going wild |
| **ridge regression** | the loss gets an extra part: a price times the sum of the squared numbers |
| **hyperparameter** | something that you choose and the model does not learn, such as this price |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n points and k numbers | O(n · k² + k³) | O(n · k² + k³) | O(n · k² + k³) |
| Space | O(n · k) | O(n · k) | O(n · k) |
| Mistake on new points | as many bends as the truth has | too many bends with a good price: nearly as good | too many bends without a price: useless |

The mistake can hardly fall below 1.2 degrees, because the thermometer itself is wrong by that much.

## The code

From [curves.py](curves.py):

```python
def powers(x: np.ndarray, degree: int) -> np.ndarray:
    """One row for each point: 1, x, x squared, and so on. More columns allow more bends."""
    return np.column_stack([x**k for k in range(degree + 1)])
```

```python
def fit(x: np.ndarray, y: np.ndarray, degree: int, calm: float = 0.0) -> np.ndarray:
    """The numbers of the best curve. `calm` is the price for large numbers (ridge regression); the first number is free."""
    X = powers(x, degree)
    price = calm * np.eye(degree + 1)
    price[0, 0] = 0
    return solve(X.T @ X + price, X.T @ y)
```

```python
def best_calm(x: np.ndarray, y: np.ndarray, x_check: np.ndarray, y_check: np.ndarray, degree: int, candidates: list[float]) -> float:
    """Chooses the price with points that were not used for learning."""
    return min(candidates, key=lambda c: mistake(fit(x, y, degree, c), x_check, y_check))
```

```python
def mistake(w: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    """The root of the mean squared mistake, in the unit of y."""
    return float(np.sqrt(((predict(w, x) - y) ** 2).mean()))
```

| File | What is in it |
| --- | --- |
| [curves.py](curves.py) | Curves that bend too much, and a price for large numbers that keeps them calm. |
| [demo.py](demo.py) | Follows a student who learns the answers by heart, and a teacher who makes learning by heart expensive. |
| [test_curves.py](test_curves.py) | Tests of the solver, the curves and the price for large numbers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Choosing the number of bends by the known points | There, more bends always look better. Use other points. |
| Putting a price on the start value too | Then the whole curve is pulled towards zero degrees. The start value is free. |
| Forgetting the scale | If one column is in metres and another in millimetres, the same price hits them very differently |
| Taking the largest price to be safe | Then the curve becomes flat, and has learned nothing |

## When to use it, and when not

- **Yes:** Few examples and a flexible model
- **Yes:** Nearly always: a small price rarely hurts
- **No:** Huge amounts of data and a simple model: there is nothing to calm down

## Try it yourself

1. What happens with an endless price?

   <details><summary>Answer</summary>

   All numbers except the start go to zero, and the curve is a flat line at the average.

   </details>

2. Why does a curve with 9 bends come so close to 12 points?

   <details><summary>Answer</summary>

   It has 10 numbers to play with. With 11 bends and 12 numbers, it could hit every single point.

   </details>

3. Which cure needs no price at all?

   <details><summary>Answer</summary>

   More examples: with 500 points, the same 9 bends are harmless.

   </details>

## Sources

- Hoerl and Kennard, *Ridge Regression*, 1970.

## The same, written in another way

- [03-overfitting-and-regularisation-v2](../03-overfitting-and-regularisation-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
