# Watching a Model

**Every single column looks exactly as it did last year. And yet a detective can tell the old orders from the new ones. How?**

![a coin would be right in half of the cases](docs/images/a-detective.svg)

Our guard by hand put numbers into boxes. Finished tests from statistics do that better: one for numbers, and one for words. They also tell you how likely it is that a difference is only chance.

But they look at each column by itself. So we hire a detective: a small model that tries to tell old orders from new ones. If it succeeds, something has changed. In the end, there is a page that you can show to people who do not write programs.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 9 seconds and about 180 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **Kolmogorov-Smirnov test** | the largest distance between two curves of numbers |
| **chi-squared test** | compares how often words occur |
| **p-value** | how often chance alone would bring about such a difference |
| **classifier two-sample test** | the detective: can a model tell old from new? |
| **drift report** | a page that says what has changed |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to compare n numbers | O(n log n) | O(n log n) | O(n log n) |
| Time to count n words | O(n) | O(n) | O(n) |
| Orders needed for a sure alarm | few, if the change is large | several hundred | very many, if it is small |

## The code

From [guard.py](guard.py):

```python
def compare(before: pd.DataFrame, now: pd.DataFrame) -> pd.DataFrame:
    """One finished test for each column. p says how often pure chance would bring about such a difference."""
    rows = []
    for c in before.columns:
        if before[c].dtype.kind == "f":
            r = ks_2samp(before[c], now[c])  # for numbers: the largest distance between the two curves
            rows.append((c, r.statistic, r.pvalue))
        else:
            counts = pd.concat([before[c].value_counts(), now[c].value_counts()], axis=1).fillna(0)  # for words: count them
            share = counts / counts.sum()
            rows.append((c, float((share.iloc[:, 0] - share.iloc[:, 1]).abs().max()), chi2_contingency(counts).pvalue))
    return pd.DataFrame(rows, columns=["column", "distance", "p"])
```

```python
def alarms(t: pd.DataFrame, limit: float = 0.01, enough: float = 0.1) -> list[str]:
    """Only shouts if it is no accident, and also large enough to matter. With several columns, the limit is shared among them."""
    return list(t.loc[(t["p"] < limit / len(t)) & (t["distance"] > enough), "column"])
```

```python
def detective(before: pd.DataFrame, now: pd.DataFrame) -> float:
    """Can a model tell from an order whether it is an old one or a new one? 50 in 100 means that it is only guessing: nothing has changed."""
    x = pd.concat([before, now], ignore_index=True)
    x["colour"] = pd.Categorical(x["colour"], COLOURS).codes
    y = np.r_[np.zeros(len(before)), np.ones(len(now))]
    m = HistGradientBoostingClassifier(max_iter=60, max_depth=4, random_state=0)
    order = np.random.default_rng(0).permutation(len(x))
    got = cross_val_predict(m, x.iloc[order], y[order], cv=3)
    return float((got == y[order]).mean())
```

```python
def report(before: pd.DataFrame, weeks: dict[str, pd.DataFrame], file: Path) -> pd.DataFrame:
    """A page that also makes sense to people who do not write programs."""
    rows = []
    for name, now in weeks.items():
        a, d = alarms(compare(before, now)), detective(before, now)
        rows.append(
            {"week": name, "columns": ", ".join(a) or "none", "detective": f"{d:.0%}", "verdict": "have a look" if a or d > 0.58 else "all quiet"}
        )
    t = pd.DataFrame(rows)
    file.write_text(f"<!DOCTYPE html><meta charset='utf-8'><title>Shoe shop</title><h1>Has anything changed?</h1>{t.to_html(index=False)}")
    return t
```

```python
def orders(n: int, seed: int, what: str = "quiet") -> pd.DataFrame:
    """A shoe shop. Something can change: the people get younger, a colour comes into fashion, or something that no single column shows."""
    rng = np.random.default_rng(seed)
    age = rng.normal(45, 12, n)
    price = 40 + age * 0.8 + rng.normal(0, 8, n)  # older customers usually buy dearer shoes
    colour = rng.choice(COLOURS, n, p=[0.6, 0.3, 0.1])
    if what == "younger":
        age -= 10
    if what == "fashion":
        colour = rng.choice(COLOURS, n, p=[0.4, 0.3, 0.3])
    if what == "hidden":  # the same ages and the same prices, but they no longer belong together
        price = rng.permutation(price)
    return pd.DataFrame({"age": age.clip(16, 90), "price": price, "colour": colour})
```

| File | What is in it |
| --- | --- |
| [guard.py](guard.py) | Noticing that the world has changed, with finished tests, a detective, and a report that you can show to others. |
| [demo.py](demo.py) | Follows a shoe shop through four weeks, and in three of them, something is different. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_guard.py](test_guard.py) | Tests of the guard. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the p-value | With very many orders, every trifle is no accident. Ask as well whether it is large enough to matter. |
| Testing a hundred columns with the same limit | Then one of them always shouts by chance. Share the limit among them. |
| Only looking at each column by itself | The connection between two columns can break without either of them changing |

## When to use it, and when not

- **Yes:** For every model that works for longer than a few weeks
- **No:** As a substitute for the real outcomes. A guard for the questions does not see whether the answers are right.

## Try it yourself

1. The detective is right in 48 of 100 cases. Has anything changed?

   <details><summary>Answer</summary>

   No. It is only guessing, as with a coin.

   </details>

2. Why is there no alarm when people are five months older, although it is no accident?

   <details><summary>Answer</summary>

   The distance is only 0.015. That is too small to matter.

   </details>

3. Age and price have not changed. Why does the detective notice something all the same?

   <details><summary>Answer</summary>

   They used to go together, and now they do not. It looks at both at once.

   </details>

## Sources

- Lopez-Paz and Oquab, *Revisiting Classifier Two-Sample Tests*, 2017; Rabanser and others, *Failing Loudly*, 2019.

## The same, written in another way

- [05-watching-a-model-v1](../05-watching-a-model-v1): by hand

---

Running AI for real. [All projects](../../index.md)
