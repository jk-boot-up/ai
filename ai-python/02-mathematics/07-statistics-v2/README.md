# Statistics with SciPy

**Is the new web page better? The same question in one line of code, and how many visitors it takes to answer it.**

![a small test misses most of it](docs/images/is-the-plan-any-good.svg)

Shuffling cards showed what a test of two groups means. SciPy gives the same answer at once, without shuffling. That leaves time for the question that should come before every test: how many people do I have to ask, so that I can find the answer at all?

The same planning helps when two AI models are compared. A test with too few examples cannot tell a good model from a lucky one.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **Fisher's exact test** | compares two shares, such as buyers among visitors; the exact form of shuffling the cards |
| **Welch's t-test** | compares two averages, such as money spent |
| **power** | how often a test notices a difference that is really there; 80% is the habit |
| **effect size** | how large the difference is, no matter how sure we are of it |
| **sample size** | how many people, or examples, are in each group |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for shares, n visitors | O(1) to count, then the test | at most O(n) | O(n), still far less than shuffling |
| Time for amounts | O(n) | O(n) | O(n) |
| Space | O(1) | O(n) | O(n) |
| Visitors needed | a large difference: 197 | 6 more in a hundred: 490 | 1 more in a hundred: 14,749 |

## The code

From [compare.py](compare.py):

```python
def compare_rates(bought_old: int, n_old: int, bought_new: int, n_new: int, sure: float = 0.95) -> Answer:
    """Compares two shares with the exact test of Fisher, and gives the range of the difference."""
    table = [[bought_new, n_new - bought_new], [bought_old, n_old - bought_old]]
    luck = float(stats.fisher_exact(table).pvalue)
    p, q = bought_old / n_old, bought_new / n_new
    error = np.sqrt(p * (1 - p) / n_old + q * (1 - q) / n_new)
    z = stats.norm.ppf((1 + sure) / 2)
    return Answer(q - p, luck, q - p - z * error, q - p + z * error)
```

```python
def compare_amounts(old: np.ndarray, new: np.ndarray) -> Answer:
    """Compares two averages with the test of Welch, which allows a different spread in each group."""
    result = stats.ttest_ind(new, old, equal_var=False)
    low, high = result.confidence_interval()
    return Answer(float(new.mean() - old.mean()), float(result.pvalue), float(low), float(high))
```

```python
def visitors_needed(p: float, q: float, power: float = 0.8, alarm: float = 0.05) -> int:
    """How many visitors each page needs, so that a true difference from p to q is noticed in `power` of all tests."""
    if p == q:
        raise ValueError("a difference of zero can never be found")
    z = stats.norm.ppf(1 - alarm / 2) + stats.norm.ppf(power)
    return int(np.ceil(z**2 * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2))
```

```python
def noticed(p: float, q: float, n: int, tests: int, seed: int) -> float:
    """Plays many tests with n visitors each, and returns how many of them notice the difference."""
    rng = np.random.default_rng(seed)
    old, new = rng.binomial(n, p, tests), rng.binomial(n, q, tests)
    return float(np.mean([compare_rates(int(a), n, int(b), n).luck < 0.05 for a, b in zip(old, new, strict=True)]))
```

| File | What is in it |
| --- | --- |
| [compare.py](compare.py) | The same question with SciPy: tests, ranges, and how many visitors are needed. |
| [demo.py](demo.py) | Follows the shop again, this time with the tools of a library, and plans the next test before it begins. |
| [test_compare.py](test_compare.py) | Tests of the library form, also against shuffling. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Beginning a test without a plan | Work out the number of visitors first, and stop when it is reached |
| Saying "there is no difference" after a small test | Say "we could not find one". With 100 visitors, a real difference is missed four times out of five. |
| Mixing up shares and amounts | Yes or no: compare shares. Money, time or weight: compare averages. |
| Reporting only that a result is certain | Give the size of the difference and its range too |

## When to use it, and when not

- **Yes:** Any comparison of two groups at work
- **Yes:** Planning how much data to collect
- **No:** Visitors that influence each other, such as a family: these tests need independent people

## Try it yourself

1. The difference you look for is half as large. How many more visitors do you need?

   <details><summary>Answer</summary>

   About four times as many: the difference is squared in the formula.

   </details>

2. Model A solves 80 of 100 tasks, model B 86 of 100. Is B better?

   <details><summary>Answer</summary>

   Ask `compare_rates(80, 100, 86, 100)`. Luck alone does that often, so test with many more tasks.

   </details>

3. Why is there a false alarm in about 5% of the tests, although the pages are the same?

   <details><summary>Answer</summary>

   Because we drew the line at 5%. A stricter line means fewer false alarms, and more visitors.

   </details>

## Sources

- Welch, *The Generalization of Student's Problem*, 1947.
- The shop is made up.

## The same, written in another way

- [07-statistics-v1](../07-statistics-v1): by hand

---

The mathematics. [All projects](../../index.md)
