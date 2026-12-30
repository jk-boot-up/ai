# Direct Preference Training with PyTorch

**The same small model, and the same people, but no judge. Is the short cut just as good?**

> **Needs a bigger machine.** With a small add-on in place of all weights, a model with 7 billion weights can be trained in this way on one graphics chip with 24 GB.

![shorter, and even better here](docs/images/how-good-is-the-short-cut.svg)

In the project about preferences, a small model learned to answer sums politely, with the help of a judge. That took many rounds of answering and marking.

Now the same model learns directly from the pairs. It never has to write a single answer while it learns. You see how little is needed for it, and what the leash does.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 32 seconds and about 590 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **DPO** | direct preference optimisation |
| **chosen and rejected** | the liked answer and the other one |
| **frozen reference** | the old model, which no longer changes |
| **off-policy** | learning from answers that were written earlier |
| **beta** | the strength of the leash |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for each step, b pairs of length n, w weights | O(b · n · w) | O(b · n · w) | O(b · n · w) |
| Space | O(w) | O(2 · w): the old model stays, too | O(2 · w) |
| People's joy | like with a judge, or better | clearly higher | hardly higher, with only a few pairs |

## The code

From [direct.py](direct.py):

```python
def ask_people(m: Model, n: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """The model answers each question twice, and somebody says which answer they like better. They are not always sure.
    If both are equally good, the pair is left out."""
    r = random.Random(seed)
    qs = [question(r) for _ in range(n)]
    a, b = answer(m, qs, seed), answer(m, qs, seed + 1)
    lead = torch.tensor([joy(*text(p)) - joy(*text(q)) for p, q in zip(a, b, strict=True)])
    a, b, lead = a[lead.abs() > 0.1], b[lead.abs() > 0.1], lead[lead.abs() > 0.1]
    first = torch.tensor([r.random() < 1 / (1 + 2.718 ** (-3 * d)) for d in lead.tolist()])[:, None]
    return torch.where(first, a, b), torch.where(first, b, a)
```

```python
def chances(m: Model, x: torch.Tensor) -> torch.Tensor:
    """The logarithm of the chance of each word."""
    return torch.cat([torch.zeros(len(x), 1), m(x[:, :-1]).log_softmax(2).gather(2, x[:, 1:, None])[..., 0]], 1)
```

```python
def whole(m: Model, x: torch.Tensor) -> torch.Tensor:
    """The logarithm of the chance of the whole answer."""
    return (chances(m, x) * where_answer(x)).sum(1)
```

```python
def direct(m: Model, liked: torch.Tensor, other: torch.Tensor, leash: float = 0.3, steps: int = 120, seed: int = 0) -> tuple[Model, list[float]]:
    """Direct preference optimisation: the liked answer is to gain more than the other one, compared with the old model."""
    old, m, g = m, copy.deepcopy(m), torch.Generator().manual_seed(seed)
    with torch.no_grad():
        before = whole(old, liked) - whole(old, other)
    way, history = torch.optim.AdamW(m.parameters(), 0.0005, weight_decay=0.0), []
    for _ in range(steps):
        i = torch.randint(len(liked), (64,), generator=g)
        lead = whole(m, liked[i]) - whole(m, other[i]) - before[i]
        loss = -nn.functional.logsigmoid(leash * lead).mean()
        way.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        history.append(loss.item())
    return m, history
```

```python
@torch.no_grad()
def look(m: Model, old: Model, n: int = 500) -> tuple[float, float, float]:
    """The joy of people, the share of right answers, and how far it has moved away from the old model."""
    r = random.Random(77)
    x = answer(m, [question(r) for _ in range(n)], 77)
    t = [text(p) for p in x]
    return sum(joy(q, a) for q, a in t) / n, sum(f"it is {int(q[0]) + int(q[4])}" in a for q, a in t) / n, (whole(m, x) - whole(old, x)).mean().item()
```

| File | What is in it |
| --- | --- |
| [direct.py](direct.py) | Learning from comparisons without a separate judge, with PyTorch: the small model that does sums learns directly from what people like better. |
| [demo.py](demo.py) | Follows a small model that learns what people like, without asking a judge. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_direct.py](test_direct.py) | Tests of learning directly from comparisons. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Looking only at the loss | It also falls if both answers become less likely, and only the bad one faster |
| Old pairs from a completely different model | Learning is best from answers that the model itself would give |
| The wrong places are counted | Only the words of the answer count, and not the question |

## When to use it, and when not

- **Yes:** As the usual next step after the lessons with questions and answers
- **No:** If right and wrong can be checked: then a reward for right answers is better

## Try it yourself

1. Why is the loss 0.69 at the very beginning?

   <details><summary>Answer</summary>

   The new model is still the same as the old one, so nobody has a lead: ln(2).

   </details>

2. How many models have to be in memory?

   <details><summary>Answer</summary>

   Two: the one that learns, and the old one.

   </details>

3. 300 pairs bring 76% right answers, and 2,002 bring 85%. Is it worth collecting more?

   <details><summary>Answer</summary>

   Yes, but each further pair brings less.

   </details>

## Sources

- Rafailov and others, *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*, 2023.

## The same, written in another way

- [12-direct-preference-training-v1](../12-direct-preference-training-v1): by hand

---

Large language models. [All projects](../../index.md)
