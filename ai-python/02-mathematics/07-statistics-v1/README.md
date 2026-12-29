# Statistics by Shuffling

**The new web page sells more than the old one. Is it better, or was it luck? Shuffle the cards, and count.**

![luck does it in 30 of 100 rounds](docs/images/shuffle-the-cards.svg)

You change something, and the numbers get better. Did the change do it, or was it luck? This is the most important question whenever two things are compared: two web pages, two medicines, or two AI models.

There is a way to answer it that needs no formula at all. Pretend that there is no difference, shuffle the results like cards, and see how often luck alone does as well.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **A/B test** | show one version to some people and the other version to others, and compare |
| **p-value** | how often luck alone would give a difference at least this large |
| **significant** | luck alone would rarely do it, by habit in fewer than 5 of 100 cases. It does not mean important. |
| **confidence interval** | the range in which the true difference probably lies |
| **bootstrap** | draw again from your own data, with putting back, to see how much a result varies |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n visitors and r rounds | O(n · r) | O(n · r) | O(n · r), slow for millions of visitors |
| Space | O(n) | O(n) | O(n + r) |
| The answer | large difference, many visitors: clear | a hint, and the need for more visitors | many comparisons at once: something always looks good by luck |

## The code

From [compare.py](compare.py):

```python
def rate(visitors: list[int]) -> float:
    """The share of visitors who bought something: 1 for yes, 0 for no."""
    return sum(visitors) / len(visitors)
```

```python
def lucky_share(old: list[int], new: list[int], rounds: int, seed: int) -> float:
    """How often is pure luck as good as what we saw?

    If the pages were the same, the labels "old" and "new" would mean nothing. So shuffle them, compare again, and count how often the
    difference is at least as large, in either direction. This is the p-value of a permutation test. O(rounds * visitors).
    """
    seen = abs(rate(new) - rate(old))
    everybody, rng, as_large = old + new, random.Random(seed), 0
    for _ in range(rounds):
        rng.shuffle(everybody)
        difference = abs(rate(everybody[len(old):]) - rate(everybody[: len(old)]))
        as_large += difference >= seen - 1e-12
    return as_large / rounds
```

```python
def likely_range(old: list[int], new: list[int], rounds: int, seed: int, sure: float = 0.95) -> tuple[float, float]:
    """The range in which the true difference probably lies: draw visitors again with replacement, and keep the middle part."""
    rng = random.Random(seed)
    differences = sorted(rate(rng.choices(new, k=len(new))) - rate(rng.choices(old, k=len(old))) for _ in range(rounds))
    cut = int(rounds * (1 - sure) / 2)
    return differences[cut], differences[-cut - 1]
```

| File | What is in it |
| --- | --- |
| [compare.py](compare.py) | Is the new page better, or was it luck? Answered by shuffling, without any formula. |
| [demo.py](demo.py) | Follows a shop that has made its web page new, and wants to know whether it sells more. |
| [test_compare.py](test_compare.py) | Tests of the shuffling and of the range of the true difference. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Stopping the test at the moment when it looks good | Decide before how many visitors you will wait for |
| Trying twenty changes and reporting the one that worked | One in twenty looks good by luck. Test that one again. |
| Reading 5% as "the chance that the pages are the same" | It is the chance of such a result if they were the same |
| Being happy about a significant difference of nothing | Look at the size of the difference too |

## When to use it, and when not

- **Yes:** Comparing two groups of any kind, when you want to understand what happens
- **No:** Very large data, where the formulas of a library give the same answer at once

## Try it yourself

1. Why do we count differences in both directions?

   <details><summary>Answer</summary>

   Because we would also have been surprised if the new page had been much worse.

   </details>

2. All 100 visitors of the new page came on Saturday, those of the old page on Monday. What is wrong?

   <details><summary>Answer</summary>

   The days may differ, not the pages. Give each visitor a page by chance, at the same time.

   </details>

3. With 500 visitors each, the range is from +2 to +10. Should the shop change the page?

   <details><summary>Answer</summary>

   Probably yes: no difference is not in the range. Even the low end is a gain, if the change is cheap.

   </details>

## Sources

- Fisher, *The Design of Experiments*, 1935.
- Efron, *Bootstrap Methods*, 1979.
- The shop is made up.

## The same, written in another way

- [07-statistics-v2](../07-statistics-v2): with the usual library

---

The mathematics. [All projects](../../index.md)
