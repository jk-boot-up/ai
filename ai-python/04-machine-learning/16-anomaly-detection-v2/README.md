# Anomaly Detection with scikit-learn

**Five thousand payments, twenty-five thefts, and one clerk who can only check fifty.**

![thefts found with fifty checks](docs/images/which-fifty.svg)

In real life, the odd ones are rare, and nobody has time to look at everything. So the question is not whether a payment is a theft. It is: which fifty should a person look at first?

This project compares a simple rule with two methods from the library, and measures them in the way that matters to the clerk.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 150 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **isolation forest** | random cuts; whoever is quickly alone is odd |
| **local outlier factor** | compares how crowded it is around a point with how crowded it is around its neighbours |
| **average precision** | 1 if all thefts are at the top of the list |
| **base rate** | how common the thing is at all, here one in two hundred |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, forest, n rows, t trees | O(t · n) | O(t · n · log s), with samples of s | O(t · n · log s) |
| Time, neighbours | O(n log n) | O(n log n) | O(n²) with many columns |
| Space | O(t · s) | O(t · s) | O(n) for the neighbours |

## The code

From [odd.py](odd.py):

```python
def forest(X: np.ndarray) -> np.ndarray:
    """How odd each payment is: higher is odder."""
    return -IsolationForest(n_estimators=200, random_state=0).fit(X).score_samples(X)
```

```python
def lonely(X: np.ndarray) -> np.ndarray:
    """How much thinner it is around a payment than around its neighbours."""
    model = make_pipeline(StandardScaler(), LocalOutlierFactor(35)).fit(X)
    return -model[-1].negative_outlier_factor_
```

```python
def only_amount(X: np.ndarray) -> np.ndarray:
    """The simple rule that everybody thinks of first: large is odd."""
    return X[:, 1]
```

```python
def found(score: np.ndarray, truth: np.ndarray, look_at: int) -> int:
    """How many thefts are among the oddest payments that a person looks at."""
    return int(truth[np.argsort(-score, kind="stable")[:look_at]].sum())
```

```python
def quality(score: np.ndarray, truth: np.ndarray) -> float:
    """Average precision: 1 if all thefts come first, and the share of thefts for pure chance."""
    return float(average_precision_score(truth, score))
```

| File | What is in it |
| --- | --- |
| [odd.py](odd.py) | Anomaly detection with scikit-learn: isolation forest and local outlier factor, measured with a few known cases. |
| [demo.py](demo.py) | Follows a bank clerk who can check fifty payments a day, out of five thousand. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_odd.py](test_odd.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Being proud of 99.5% right | Whoever never finds a theft gets that as well. Count the thefts that were found. |
| One rule for one column | The thief does not have to spend much. Look at everything together. |
| Letting the machine block the card alone | Most odd payments are honest. Let a person look, or ask the customer. |

## When to use it, and when not

- **Yes:** Making a short list for a person to check
- **No:** When many thefts are known: learn from them directly, for example with boosting

## Try it yourself

1. The clerk checks 100 in place of 50. How many more thefts are found?

   <details><summary>Answer</summary>

   None here: 19 in both cases. The rest look like ordinary payments.

   </details>

2. Why are six thefts never near the top?

   <details><summary>Answer</summary>

   They have an ordinary hour, amount and distance. With these four columns, nobody can see them.

   </details>

3. What would help to find them?

   <details><summary>Answer</summary>

   Another column, such as the kind of shop or the country.

   </details>

## Sources

- Liu, Ting and Zhou, *Isolation Forest*, 2008; Breunig and others, *LOF*, 2000.
- The payments are made up.

## The same, written in another way

- [16-anomaly-detection-v1](../16-anomaly-detection-v1): by hand

---

Machine learning. [All projects](../../index.md)
