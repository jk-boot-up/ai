# Scaling Laws

**Bigger model, or more text? The errors of small models follow a straight line. With it, you can look into the future.**

![too small, too large, and just right](docs/images/how-to-spend-the-budget.svg)

Training a large model costs many millions. Nobody would like to find out only afterwards that it was too large, or that it had read too little.

Fortunately, there is a rule. If you train many small models and draw their errors in the right way, they lie on a straight line. Here, we find it by hand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 70 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **scaling law** | a rule for how the error falls with size, text or work |
| **power law** | twice as large always means the same share less |
| **logarithm** | makes a straight line out of such a rule |
| **compute budget** | how much calculating one can afford |
| **extrapolation** | going on with the line, to where nobody has measured yet |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to train, k weights, n examples | O(n · k² + k³) | the same | the same |
| Time to find the rule from m measurements | O(m) | O(m) | O(m) |
| Prediction | close to what was measured: good | a few times larger: usable | far beyond: something else may become scarce |

## The code

From [scaling.py](scaling.py):

```python
def world(x: np.ndarray) -> np.ndarray:
    """What is to be learned: a line with ever finer waves. However large a model is, there is always something more to discover."""
    return sum(np.sin(2.0**k * x + k) / 1.7**k for k in range(9))
```

```python
def error(knots: int, examples: int, seed: int = 0) -> float:
    """Trains a model with this many weights (a line through `knots` movable points) on this many examples, and measures its error on new ones."""
    r, at = np.random.default_rng(seed), np.linspace(0, 6, knots)

    def table(x: np.ndarray) -> np.ndarray:
        return np.maximum(0, 1 - np.abs(x[:, None] - at) / (at[1] - at[0]))
    x = r.uniform(0, 6, examples)
    y = world(x) + r.normal(0, 0.3, examples)
    A = table(x)
    w = np.linalg.solve(A.T @ A + 0.05 * np.eye(knots), A.T @ y)
    new = np.linspace(0, 6, 1500)
    return float(((table(new) @ w - world(new)) ** 2).mean())
```

```python
def average(knots: int, examples: int, times: int = 5) -> float:
    return float(np.mean([error(knots, examples, s) for s in range(times)]))
```

```python
def rule(size: np.ndarray, err: np.ndarray) -> tuple[float, float]:
    """Fits error = a / size^b. If you take the logarithm of both, that is a straight line."""
    b, a = np.polyfit(np.log(size), np.log(err), 1)
    return float(np.exp(a)), float(-b)
```

```python
def best_split(budget: int, shares: list[int]) -> list[tuple[int, int, float]]:
    """The budget is weights times examples, because every example has to go through all weights. Tries out several ways of dividing it."""
    return [(k, budget // k, average(k, budget // k)) for k in shares]
```

| File | What is in it |
| --- | --- |
| [scaling.py](scaling.py) | Bigger model or more text? Finds the rule behind the errors of many small models, by hand. |
| [demo.py](demo.py) | Follows many small models that are given more weights, more examples, or both. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_scaling.py](test_scaling.py) | Tests of the rule. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Making only one of them larger | Then the other one becomes the bottleneck, and the line bends |
| Going on with the line for ever | A rule holds as long as nothing new gets in the way |
| Measuring each point only once | Luck moves it up or down. Take the average of several. |

## When to use it, and when not

- **Yes:** Before every expensive training
- **No:** If you cannot measure several small cases

## Try it yourself

1. The error is 10 / weights. How much smaller does it get with twice as many weights?

   <details><summary>Answer</summary>

   Half as large, always.

   </details>

2. The budget is 40,000, and the model has 32 weights. How many examples are possible?

   <details><summary>Answer</summary>

   40,000 / 32 = 1,250.

   </details>

3. Why is the large model worse with 100 examples?

   <details><summary>Answer</summary>

   It has more weights than examples, and so it learns every accident.

   </details>

## Sources

- Kaplan and others, *Scaling Laws for Neural Language Models*, 2020; Hoffmann and others, *Training Compute-Optimal Large Language Models*, 2022.

## The same, written in another way

- [03-scaling-laws-v2](../03-scaling-laws-v2): with the usual library

---

Large language models. [All projects](../../index.md)
