# Model Selection

**Who is the best cook? And was the winner good, or only lucky?**

![each pile is the exam once](docs/images/everybody-is-asked-once.svg)

If you let many models compete, one of them always wins. That does not mean that it is good. Among a hundred dice, there is one that has guessed a lot of things right.

This project shows three honest tools: examine everybody once, put an exam around the whole contest, and ask how often pure luck would have done the same.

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
| **cross-validation** | every example is in the exam once |
| **fold** | one of the piles |
| **nested cross-validation** | an exam around the whole choice |
| **winner's curse** | the winner was usually lucky as well, and does worse the next time |
| **permutation test** | swapping things at random, to see what luck alone can do |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Trainings for one model, k piles | O(k) | O(k) | O(n): every example is its own pile |
| Trainings for a choice among m models | O(m · k) | O(m · k) | O(m · k) |
| Trainings with an exam around it | O(m · k²) | O(m · k²) | O(m · k²) |
| Space | O(n) | O(n) | O(n) |

## The code

From [choose.py](choose.py):

```python
def folds(n: int, k: int, rng: np.random.Generator) -> list[np.ndarray]:
    """Deals the examples into k piles, like cards. O(n)."""
    return [np.sort(pile) for pile in np.array_split(rng.permutation(n), k)]
```

```python
def exams(model: Model, X: np.ndarray, y: np.ndarray, piles: list[np.ndarray]) -> np.ndarray:
    """Every pile is the exam once, and the others are for learning. Returns one mark for each pile. O(k * one learning)."""
    marks = []
    for pile in piles:
        learn = np.setdiff1d(np.arange(len(y)), pile)
        marks.append(np.mean(model(X[learn], y[learn], X[pile]) == y[pile]))
    return np.array(marks)
```

```python
def choose(models: dict[str, Model], X: np.ndarray, y: np.ndarray, k: int, rng: np.random.Generator) -> tuple[str, float]:
    """The model with the best average mark, and this mark. It flatters: the winner was also lucky."""
    piles = folds(len(y), k, rng)
    marks = {name: exams(m, X, y, piles).mean() for name, m in models.items()}
    best = max(marks, key=marks.get)
    return best, float(marks[best])
```

```python
def honest(models: dict[str, Model], X: np.ndarray, y: np.ndarray, k: int, rng: np.random.Generator) -> float:
    """An exam around the whole choice: choose with the learning piles only, then test the winner on a pile that had no say. O(k² * models)."""
    marks = []
    for pile in folds(len(y), k, rng):
        learn = np.setdiff1d(np.arange(len(y)), pile)
        name, _ = choose(models, X[learn], y[learn], k, rng)
        marks.append(np.mean(models[name](X[learn], y[learn], X[pile]) == y[pile]))
    return float(np.mean(marks))
```

```python
def by_chance(a: np.ndarray, b: np.ndarray, rng: np.random.Generator, tries: int = 10_000) -> float:
    """a and b say for each question whether each model was right. Swaps the two at random: how often is the difference at least as large by pure luck?"""
    d = a.astype(float) - b.astype(float)
    real = abs(d.mean())
    signs = rng.choice([-1, 1], (tries, len(d)))
    return float(np.mean(np.abs((signs * d).mean(axis=1)) >= real - 1e-12))
```

| File | What is in it |
| --- | --- |
| [choose.py](choose.py) | Choosing fairly between many models: folds by hand, an exam inside the exam, and is the winner really better? |
| [demo.py](demo.py) | Follows a cooking contest: who is the best cook, and was the winner only lucky? |
| [test_choose.py](test_choose.py) | Tests of the folds, the choice and the comparison. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reporting the mark with which the winner was chosen | It flatters. Test the winner on data that had no say. |
| Different piles for different models | Give everybody the same questions, or luck decides |
| Celebrating one percent | Ask first how large the difference could be by pure luck |

## When to use it, and when not

- **Yes:** Whenever you choose something: a model, a setting, a column
- **No:** Dealing cards at random if the order in time matters, or if several rows belong to the same person

## Try it yourself

1. Why did the best die get 61%?

   <details><summary>Answer</summary>

   Among a hundred dice, one is lucky. The next time, it gets 50% again.

   </details>

2. You have tried 500 settings. What will you probably be told by the best mark?

   <details><summary>Answer</summary>

   Something too good. Put an exam around the search.

   </details>

3. What do you do if two models are equally good?

   <details><summary>Answer</summary>

   Take the simpler one.

   </details>

## Sources

- Stone, *Cross-Validatory Choice and Assessment of Statistical Predictions*, 1974; Cawley and Talbot, *On Over-fitting in Model Selection*, 2010.
- The dishes are made up.

## The same, written in another way

- [20-model-selection-v2](../20-model-selection-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
