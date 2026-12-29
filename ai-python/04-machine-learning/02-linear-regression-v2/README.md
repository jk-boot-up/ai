# Linear Regression with scikit-learn

**Size, floor and the way to the station: a fair price from three things at once.**

![on flats that it has never seen](docs/images/does-more-knowledge-help.svg)

A flat is more than its size. With the library, a model with three columns, or with three hundred, takes the same two lines of code as a model with one.

The numbers that it learns can be read like a price list. That is the great strength of a linear model, and also its trap: the numbers are easy to misread. This project shows two ways of doing that.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 180 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **coefficient, or weight** | how much the price changes for one more in this column, while all others stay as they are |
| **mean absolute error** | by how much the model is usually wrong, in the unit of the price |
| **collinear** | two columns that say almost the same |
| **least squares** | the method that finds the numbers with the smallest squared mistakes |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n rows and k columns | O(n · k²) | O(n · k²) | O(n · k²): heavy for many thousands of columns |
| Space | O(n · k) | O(n · k) | O(n · k) |
| Mistake on new flats | all that matters is in the table: only the noise is left | here 16 thousand | an important column is missing |

## The code

From [flats.py](flats.py):

```python
def fit(table: pd.DataFrame, columns: list[str]) -> LinearRegression:
    return LinearRegression().fit(table[columns], table["price"])
```

```python
def by_numpy(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """The same numbers from the least-squares solver; the last one is the start value."""
    return np.linalg.lstsq(np.column_stack([X, np.ones(len(X))]), y, rcond=None)[0]
```

```python
def usual_mistake(model: LinearRegression, table: pd.DataFrame, columns: list[str]) -> float:
    """The mean absolute error: by how many thousands the model is usually wrong."""
    return float(np.abs(model.predict(table[columns]) - table["price"]).mean())
```

| File | What is in it |
| --- | --- |
| [flats.py](flats.py) | Prices from several columns at once, with scikit-learn and with plain NumPy. |
| [demo.py](demo.py) | Follows the search for a flat again, now with the floor and the way to the station. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_flats.py](test_flats.py) | Tests of the model with several columns. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Comparing weights with different units | One square metre and one minute are not the same. Compare what a usual difference does to the price. |
| Two columns that say the same | The predictions stay good, but the single weights mean nothing. Leave one out. |
| Reading a weight as a cause | It says what goes together in this table, and nothing more |
| Words such as the district as numbers 1, 2, 3 | Make one yes or no column for each district |

## When to use it, and when not

- **Yes:** Tables with a handful of columns, when people want to know why
- **No:** When columns work together in twisted ways: trees are better at that

## Try it yourself

1. What does the model say about 80 square metres on floor 2, five minutes from the station?

   <details><summary>Answer</summary>

   About 3.0 · 80 + 2.9 · 2 - 2.2 · 5 + 85, so roughly 320 thousand.

   </details>

2. The true value for a floor is 4, but the model learned 2.9. Why?

   <details><summary>Answer</summary>

   With 150 flats and a lot of noise, a small effect cannot be measured well. With 5,000 it is close.

   </details>

3. How would you let the model know that the ground floor is special?

   <details><summary>Answer</summary>

   Add a column that is 1 for the ground floor and 0 for all others.

   </details>

## Sources

- The flats are made up.

## The same, written in another way

- [02-linear-regression-v1](../02-linear-regression-v1): by hand

---

Machine learning. [All projects](../../index.md)
