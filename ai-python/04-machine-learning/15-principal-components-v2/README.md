# Principal Components with scikit-learn

**A handwritten digit has 64 points. Twenty numbers are enough to read it, and noise is washed off as well.**

![a recipe in place of a picture](docs/images/back-to-the-picture.svg)

Handwritten digits have 64 points each. But neighbouring points mostly say the same, and the corners are always white. So there is a lot of repetition in there.

With the library, this project makes the digits three times smaller, draws a map of them, reads them from their shadow, and cleans dirty ones.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 140 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **explained variance** | which part of all differences a direction shows |
| **reconstruction** | calculating back from few numbers to all points |
| **`n_components`** | how many directions are kept; a number below 1 means a share |
| **denoising** | removing noise by keeping only the strong directions |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n rows, k columns, d kept | O(n · k · d) with the quick random method | O(n · k²) | O(n · k² + k³) for all directions |
| Space | O(k · d) | O(n · k) | O(n · k + k²) |
| Quality | neighbouring points that repeat each other | a third of the numbers is enough | pure noise: nothing can be left out |

## The code

From [shadow.py](shadow.py):

```python
def needed(X: np.ndarray, share: float) -> int:
    """How many directions show at least this share of all differences."""
    return int(PCA(share, svd_solver="full").fit(X).n_components_)
```

```python
def rebuilt(X: np.ndarray, keep: int) -> np.ndarray:
    """Every digit from only `keep` numbers."""
    model = PCA(keep, random_state=0).fit(X)
    return model.inverse_transform(model.transform(X))
```

```python
def reading(X: np.ndarray, y: np.ndarray, keep: int | None = None) -> float:
    """How well the digits are read, with all 64 points or only a few numbers. The shadow is learned inside each exam."""
    reader = LogisticRegression(max_iter=500)
    model = reader if keep is None else make_pipeline(PCA(keep, random_state=0), reader)
    return float(cross_val_score(model, X / 16, y, cv=5).mean())
```

```python
def cleaned(X: np.ndarray, noise: float, keep: int, seed: int = 0) -> tuple[float, float]:
    """Adds noise and removes it again with the directions of clean digits. Returns how wrong the points are before and after."""
    dirty = X + np.random.default_rng(seed).normal(0, noise, X.shape)
    model = PCA(keep, random_state=0).fit(X)
    clean = model.inverse_transform(model.transform(dirty))
    return float(np.sqrt(((dirty - X) ** 2).mean())), float(np.sqrt(((clean - X) ** 2).mean()))
```

| File | What is in it |
| --- | --- |
| [shadow.py](shadow.py) | Principal components with scikit-learn: digits as a map, as a few strokes, and without noise. |
| [demo.py](demo.py) | Follows the post office again, which wants to store its handwritten digits in less space. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_shadow.py](test_shadow.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Learning the directions from all data before the exam | Put them into the pipeline, so that they are learned inside each exam |
| Keeping a fixed number out of habit | Look at the curve, or say which share you need |
| Thinking that it is always better | It throws away what differs little. Sometimes exactly that is the answer. |

## When to use it, and when not

- **Yes:** Before methods that suffer from many columns, such as nearest neighbours
- **Yes:** A first map of unknown data
- **No:** When each column must keep its own name for an explanation

## Try it yourself

1. How much space do 20 numbers need, compared with 64?

   <details><summary>Answer</summary>

   Less than a third, plus one table with the 20 directions for all digits together.

   </details>

2. Why are three points of no use at all?

   <details><summary>Answer</summary>

   They are white in every single digit.

   </details>

3. Why does cleaning work?

   <details><summary>Answer</summary>

   Noise goes in all 64 directions equally. By keeping only 15, most of it is thrown away.

   </details>

## Sources

- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [15-principal-components-v1](../15-principal-components-v1): by hand

---

Machine learning. [All projects](../../index.md)
