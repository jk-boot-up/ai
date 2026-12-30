# Direct Preference Training

**Why hire a judge, if the guests have already said what they like? A waiter learns from them directly.**

![the nice one is to get a lead](docs/images/learn-directly-from-it.svg)

In order to learn from comparisons, we first trained a judge, and then let the model practise for the judge. That works, but it is a long way round.

Direct preference optimisation leaves the judge out. What people liked becomes likelier, and what they did not like becomes less likely. Here, a waiter learns in this way how to talk to guests, with a table of next words that you can calculate by hand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 7 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **direct preference optimisation** | DPO: learning from comparisons without a judge |
| **reference model** | the old habits, with which everything is compared |
| **log-probability** | how likely a whole sentence is, as a sum over its words |
| **beta** | the leash: how strongly it holds on to the old habits |
| **bigram table** | which word follows which |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for each round, p pairs of n words, v different words | O(p · n · v) | O(p · n · v) | O(p · n · v) |
| Space | O(v²) | O(v²) | O(v²) |
| Kindness | rises quickly | rises | rises, but he always says the same thing |

## The code

From [waiter.py](waiter.py):

```python
def habits() -> np.ndarray:
    """Counts which word follows which. The table holds points: the more, the likelier."""
    count = np.full((len(WORDS), len(WORDS)), 0.01)
    for s in SAID:
        n = numbers(s)
        np.add.at(count, (n[:-1], n[1:]), 1)
    return np.log(count)
```

```python
def chance(table: np.ndarray, sentence: str) -> tuple[float, np.ndarray]:
    """The logarithm of the chance of a whole sentence, and how it changes with each place of the table."""
    n, p = numbers(sentence), softmax(table)
    slope = np.zeros_like(table)
    for a, b in zip(n[:-1], n[1:], strict=True):
        slope[a] -= p[a]
        slope[a, b] += 1
    return float(sum(np.log(p[a, b]) for a, b in zip(n[:-1], n[1:], strict=True))), slope
```

```python
def say(table: np.ndarray, r: np.random.Generator, longest: int = 12) -> str:
    p, w, out = softmax(table), 0, []
    while len(out) < longest:
        w = int(r.choice(len(WORDS), p=p[w]))
        if w == 1:
            break
        out.append(WORDS[w])
    return " ".join(out)
```

```python
def kindness(sentence: str) -> int:
    w = sentence.split()
    return len(KIND & set(w)) - 2 * len(RUDE & set(w))
```

```python
def guests(table: np.ndarray, n: int, seed: int = 0) -> list[tuple[str, str]]:
    """The waiter says two things, and the guest says which one was nicer. If both are equally nice, the pair does not count."""
    r, pairs = np.random.default_rng(seed), []
    while len(pairs) < n:
        a, b = say(table, r), say(table, r)
        if kindness(a) != kindness(b):
            pairs.append((a, b) if kindness(a) > kindness(b) else (b, a))
    return pairs
```

```python
def loss(table: np.ndarray, old: np.ndarray, pairs: list[tuple[str, str]], leash: float) -> tuple[float, np.ndarray]:
    """How much more has the liked sentence gained than the other one, compared with the old habits? That is what is to grow."""
    total, slope = 0.0, np.zeros_like(table)
    for good, bad in pairs:
        (g, gs), (b, bs) = chance(table, good), chance(table, bad)
        lead = leash * ((g - chance(old, good)[0]) - (b - chance(old, bad)[0]))
        total += np.log1p(np.exp(-lead))
        slope -= leash * (gs - bs) / (1 + np.exp(lead))              # the clearer the lead, the less there is to learn
    return total / len(pairs), slope / len(pairs)
```

```python
def learn(old: np.ndarray, pairs: list[tuple[str, str]], leash: float = 1.0, steps: int = 60, rate: float = 1.0) -> tuple[np.ndarray, list[float]]:
    table, history = old.copy(), []
    for _ in range(steps):
        value, slope = loss(table, old, pairs, leash)
        table -= rate * slope
        history.append(value)
    return table, history
```

```python
def variety(table: np.ndarray, n: int = 500) -> int:
    r = np.random.default_rng(3)
    return len({say(table, r) for _ in range(n)})
```

| File | What is in it |
| --- | --- |
| [waiter.py](waiter.py) | The same without a separate judge, by hand: a waiter with a table of next words learns directly from comparisons. |
| [demo.py](demo.py) | Follows a waiter who learns from his guests how to talk to them. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_waiter.py](test_waiter.py) | Tests of the waiter. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting the old habits | Without a comparison with them, the language itself breaks |
| Pairs that differ in too many things | Then nobody knows what it was that people liked |
| Learning for too long | With only a few pairs, he learns these by heart |

## When to use it, and when not

- **Yes:** If the comparisons are already there
- **No:** If the model is to find new ways: it only learns from answers that already exist

## Try it yourself

1. At the beginning, neither of the two has gained anything. How large is the loss?

   <details><summary>Answer</summary>

   ln(2) = 0.69.

   </details>

2. The liked sentence has gained 2, and the other one has lost 1. How large is the lead, with a leash of 1?

   <details><summary>Answer</summary>

   3.

   </details>

3. What does the round learn from a pair with a very large lead?

   <details><summary>Answer</summary>

   Almost nothing. That pair is already clear.

   </details>

## Sources

- Rafailov and others, *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*, 2023.

## The same, written in another way

- [12-direct-preference-training-v2](../12-direct-preference-training-v2): with the usual library

---

Large language models. [All projects](../../index.md)
