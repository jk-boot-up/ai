# Is the Model Fair?

**The valley is worse off, and so are the young. But how do those fare who are both? Almost nobody looks there.**

![hidden in both of the averages](docs/images/two-things-at-once.svg)

We measured two groups by hand, and found that good payers in the valley got fewer loans. A finished library measures any number of groups, and all their combinations. There, something comes to light that neither of the two numbers had shown.

After that, you repair it, at three different places: with better answers to learn from, during the learning, and at the very end. Each of them has a price, and none of them takes the decision off your hands.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 13 seconds and about 190 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **intersectional fairness** | looking at people who belong to several groups at once |
| **true positive rate** | how many of the good payers get a yes |
| **in-processing** | stepping in while the model is learning |
| **post-processing** | stepping in after the learning, with a limit for each group |
| **confidence** | how far a number can be trusted if only a few people stand behind it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to measure n people | O(n) | O(n) | O(n) |
| Number of groups with k properties of two kinds each | O(k), one at a time | O(2^k) | O(2^k), and then most groups are tiny |
| Time for learning with a condition | a few normal trainings | about twenty normal trainings | it finds no solution |

The people are invented, so that we know the truth: all four groups pay back equally often. In real life, you do not know that, and have to find it out first.

## The code

From [bench.py](bench.py):

```python
def measure(p: pd.DataFrame, yes: np.ndarray, groups: list[str]) -> pd.DataFrame:
    """One table with a line for each group, and for each combination of groups."""
    m = MetricFrame(
        metrics={"people": count, "yes": selection_rate, "good": true_positive_rate}, y_true=p["pays"], y_pred=yes, sensitive_features=p[groups]
    )
    return m.by_group
```

```python
def gap(p: pd.DataFrame, yes: np.ndarray, groups: list[str]) -> float:
    """The difference between the best and the worst group, among those who would pay back."""
    t = measure(p, yes, groups)["good"]
    return float(t.max() - t.min())
```

```python
def plain(p: pd.DataFrame, answer: np.ndarray) -> LogisticRegression:
    return LogisticRegression().fit(p[COLUMNS], answer)
```

```python
def while_learning(p: pd.DataFrame, answer: np.ndarray, allowed: float) -> ExponentiatedGradient:
    """Steps in during the learning: be as right as you can, but the groups may only differ by so much."""
    return ExponentiatedGradient(LogisticRegression(), TruePositiveRateParity(difference_bound=allowed), max_iter=20).fit(
        p[COLUMNS], answer, sensitive_features=both(p)
    )
```

```python
def afterwards(m: LogisticRegression, p: pd.DataFrame, answer: np.ndarray) -> ThresholdOptimizer:
    """Steps in at the end: the model stays as it is, and each group gets a limit of its own. For that, you have to ask everybody for their group."""
    return ThresholdOptimizer(estimator=m, constraints="true_positive_rate_parity", prefit=True, predict_method="predict_proba").fit(
        p[COLUMNS], answer, sensitive_features=both(p)
    )
```

```python
def people(n: int = 12_000, seed: int = 0) -> pd.DataFrame:
    """Two parts of a town, and young and older people. All of them pay back equally often. But for the young ones in the valley, the papers look the worst."""
    rng = np.random.default_rng(seed)
    valley, young = rng.random(n) < 0.4, rng.random(n) < 0.35
    careful = rng.normal(0, 1, n)  # what really counts, and what nobody can see
    return pd.DataFrame(
        {
            "savings": careful + rng.normal(0, 0.6, n) - 0.3 * valley - 0.2 * young - 0.9 * (valley & young),
            "income": careful + rng.normal(0, 1, n) - 0.2 * young,
            "street": np.where(valley, 1.0, -1.0) + rng.normal(0, 0.7, n),
            "years": np.where(young, 2.0, 12.0) + rng.normal(0, 2, n),
            "part": np.where(valley, "valley", "hill"),
            "age": np.where(young, "young", "older"),
            "pays": rng.random(n) < 1 / (1 + np.exp(-(1.8 * careful + 0.4))),
        }
    )
```

| File | What is in it |
| --- | --- |
| [bench.py](bench.py) | Measuring and repairing fairness with a finished library: many groups at once, and three places at which you can step in. |
| [demo.py](demo.py) | Follows a bank that measures every group, and then every combination of groups. |
| [test_bench.py](test_bench.py) | Tests of the bench. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Measuring each property only by itself | The worst off are often those who belong to two groups at once |
| Drawing conclusions from thirty people | With small numbers, a gap of thirty percent can be pure chance |
| Leaving the choice to the library | It can fulfil a condition. Which one is right has to be decided by people, and often there is a law about it. |

## When to use it, and when not

- **Yes:** Whenever a model decides about people: loans, jobs, flats, schools
- **No:** Limits for each group where the law forbids treating people differently because of their group. Ask somebody who knows.

## Try it yourself

1. The valley has 55 percent, and the young have 53. What do the young people in the valley have?

   <details><summary>Answer</summary>

   Only 36 percent. You cannot work that out from the other two, but have to measure it.

   </details>

2. What does it cost to press the gap down to 1 percent during the learning?

   <details><summary>Answer</summary>

   About three percentage points of right decisions: 69.7 instead of 72.4.

   </details>

3. With 100 people, the gap is anywhere between 0 and 33 percent. What does that mean?

   <details><summary>Answer</summary>

   That with so few people you cannot say anything. Collect more before you judge.

   </details>

## Sources

- Agarwal and others, *A Reductions Approach to Fair Classification*, 2018; Hardt, Price and Srebro, *Equality of Opportunity in Supervised Learning*, 2016; Buolamwini and Gebru, *Gender Shades*, 2018.

## The same, written in another way

- [01-fairness-v1](../01-fairness-v1): by hand

---

Trust and safety. [All projects](../../index.md)
