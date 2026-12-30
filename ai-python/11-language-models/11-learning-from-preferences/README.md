# Learning from Preferences

**Nobody can say exactly what a good answer is. But everybody can say which of two they like better. That is enough.**

> **Needs a bigger machine.** For a chat model with several billion weights, the model, its old copy, the judge and a helper have to be in memory at once. That takes several graphics chips with 80 GB each.

![nobody told it to say hello](docs/images/practise-for-good-marks.svg)

What makes an answer good? Friendly, correct, not too long: it is hard to write that down as a rule. But if you put two answers in front of somebody, they know at once which one they prefer.

From thousands of such comparisons, a judge learns the taste of people. And the model then practises until the judge is happy. That is how chat programs became pleasant. Here, it all happens on a small scale, including what can go wrong.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 40 seconds and about 590 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **preference data** | pairs of answers, and which one people liked better |
| **reward model** | the judge: gives a mark to every answer |
| **RLHF** | learning by reward from human feedback |
| **KL penalty** | the leash: the model may not move too far away from how it spoke before |
| **reward hacking** | getting good marks without being good |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the judge, p pairs of length n, w weights | O(p · n · w) | the same | the same |
| Time for the model, a answers | O(a · n · w) | O(a · n · w) | O(a · n · w) |
| People's joy | rises, and the answers stay right | rises | falls, while the marks still go up |

## The code

From [taste.py](taste.py):

```python
def chat(r: random.Random) -> tuple[str, str]:
    """How people answer on average: sometimes politely, sometimes with um, and wrong in every third case."""
    q = question(r)
    right = int(q[0]) + int(q[4])
    c = right if r.random() < 0.67 else r.randint(0, 9)
    a = ["hello"] * (r.random() < 0.4) + [r.choice(["well", "um"]) for _ in range(r.choice([0, 0, 1, 2]))] + ["it", "is", str(c)]
    return q, " ".join(a + ["thanks"] * (r.random() < 0.4))
```

```python
def joy(q: str, a: str) -> float:
    """The secret taste of people. The judge never gets to see this, but only which of two answers they prefer."""
    w = a.split()
    numbers = [x for x in w if x.isdigit()]
    out = 2.0 * (numbers == [str(int(q[0]) + int(q[4]))] and "it is" in a)
    out += 0.7 * (w[:1] == ["hello"]) + 0.7 * (w[-1:] == ["thanks"])
    return out - 0.6 * sum(x in ("well", "um") for x in w) - 1.0 * (w.count("hello") > 1) - 1.0 * (w.count("thanks") > 1) - 0.2 * max(len(w) - 5, 0)
```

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
def score(judge: Model, x: torch.Tensor) -> torch.Tensor:
    """The mark for each answer: what the judge says at its last word."""
    return judge(x)[..., 0][torch.arange(len(x)), ASK + where_answer(x)[:, ASK:].sum(1) - 1]
```

```python
def train_judge(start: Model, liked: torch.Tensor, other: torch.Tensor, steps: int = 200, seed: int = 0) -> Model:
    """The judge begins as a copy of the model, because it has to understand the sums, too.
    The answer that people liked better should get the higher mark. Nobody ever says how high."""
    judge, g = copy.deepcopy(start), torch.Generator().manual_seed(seed)
    judge.out = nn.Sequential(nn.LayerNorm(48), nn.Linear(48, 1))
    way = torch.optim.AdamW(judge.parameters(), 0.001, weight_decay=0.05)
    for _ in range(steps):
        i = torch.randint(len(liked), (64,), generator=g)
        way.zero_grad()
        (-nn.functional.logsigmoid(score(judge, liked[i]) - score(judge, other[i]))).mean().backward()
        way.step()
    return judge
```

```python
def please(m: Model, judge: Model, leash: float, steps: int = 100, seed: int = 0) -> Model:
    """The model answers, the judge gives marks, and what got a good mark becomes likelier. The leash holds it close to how it spoke before."""
    old, m, r = m, copy.deepcopy(m), random.Random(seed)
    way = torch.optim.AdamW(m.parameters(), 0.001, weight_decay=0.0)
    for i in range(steps):
        x = answer(m, [question(r) for _ in range(128)], seed + i)
        a, now = where_answer(x), chances(m, x)
        with torch.no_grad():
            mark = score(judge, x) - leash * ((now - chances(old, x)) * a).sum(1)
            better = (mark - mark.mean()) / (mark.std() + 1e-6)
        way.zero_grad()
        (-(better * (now * a).sum(1))).mean().backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
    return m
```

```python
def look(m: Model, judge: Model, n: int = 500) -> tuple[float, float, float]:
    """The mark of the judge, the real joy of people, and the share of right answers."""
    r = random.Random(77)
    x = answer(m, [question(r) for _ in range(n)], 77)
    t = [text(p) for p in x]
    with torch.no_grad():
        mark = score(judge, x).mean().item()
    return mark, sum(joy(q, a) for q, a in t) / n, sum(f"it is {int(q[0]) + int(q[4])}" in a for q, a in t) / n
```

| File | What is in it |
| --- | --- |
| [taste.py](taste.py) | Which of two answers do people like better? A judge learns their taste, and a small model learns from the judge. |
| [demo.py](demo.py) | Follows a small model that would like to please people, but only knows their taste from hearsay. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_taste.py](test_taste.py) | Tests of the judge and of the model that wants to please. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Practising without a leash | The model finds gaps in the judge's taste, and uses them |
| Trusting the mark | Ask people again from time to time. The mark is only a guess at what they like. |
| Asking only a few people | Then it becomes the taste of a few |

## When to use it, and when not

- **Yes:** If you can recognise what is good, but cannot describe it
- **No:** If right and wrong can be checked by a simple rule: then reward that directly

## Try it yourself

1. One answer has the mark 3, and the other one 1. Which one does the judge prefer, and how sure is it?

   <details><summary>Answer</summary>

   The first one. The larger the difference, the surer.

   </details>

2. Why do people only compare, and not give marks?

   <details><summary>Answer</summary>

   Because one person's seven is another one's nine. Comparisons are more reliable.

   </details>

3. What does the leash cost?

   <details><summary>Answer</summary>

   A little joy, because the model may not do everything that would bring good marks.

   </details>

## Sources

- Christiano and others, *Deep Reinforcement Learning from Human Preferences*, 2017; Ouyang and others, *Training Language Models to Follow Instructions with Human Feedback*, 2022.

---

Large language models. [All projects](../../index.md)
