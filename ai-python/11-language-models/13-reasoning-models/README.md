# Reasoning Models

**Nobody told it to think. It only got a point for every right result. After a short while, it always made notes.**

> **Needs a bigger machine.** Large thinking models are trained with this method on hundreds of graphics chips. Small ones with one or two billion weights can be trained on one chip with 24 GB.

![it has discovered thinking by itself](docs/images/only-the-result-counts.svg)

If you ask somebody for the sum of six numbers, they do not blurt out the answer. They add up one after the other, perhaps on a piece of paper. Can a language model do that, too?

It can. And what is even more astonishing: it can find out by itself that it is worth it. You only have to reward right results. This is how the newest thinking models came about, and here it happens in one minute on your computer.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 42 seconds and about 1110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **chain of thought** | the notes that a model writes before it answers |
| **reasoning model** | a model that thinks before it answers |
| **verifiable reward** | a point for a result that can be checked |
| **GRPO** | several answers to the same question compete with each other |
| **self-consistency** | ask several times, and take the most frequent answer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer with n numbers | O(1) words, without notes | O(n) words | O(n) words, and more, if it ponders for too long |
| Time for the rewards, q questions with g answers | O(q · g · n) | O(q · g · n) | O(q · g · n) |
| Right results | nearly all, with notes | a third, with mixed habits | about one in ten, off the top of its head |

## The code

From [think.py](think.py):

```python
def notes(q: list[int]) -> list[int]:
    """Adds up one after the other: each number is the last digit of the sum so far."""
    out, s = [], q[0]
    for d in q[1:]:
        s = (s + d) % 10
        out.append(s)
    return out
```

```python
def written(q: list[int], think: bool, slip: float = 0.0, r: random.Random | None = None) -> list[int]:
    """question = [notes] so answer <end>. With `slip`, there is a mistake in the notes from time to time."""
    n, a = notes(q), solution(q)
    if think and r and r.random() < slip:
        i = r.randrange(len(n))
        n[i:] = [(v + r.randint(1, 9)) % 10 for v in n[i:]]
        a = n[-1]
    return [3 + d for d in q] + [1] + ([3 + v for v in n] if think else []) + [2, 3 + a, 0]
```

```python
def read(m: Model, thinkers: float, steps: int, slip: float = 0.0, seed: int = 0, rate: float = 0.003) -> None:
    """Reads solved exercises. `thinkers` is the share of those that show their notes."""
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        rows = [written(question(r), r.random() < thinkers, slip, r) for _ in range(64)]
        x = torch.tensor([row + [0] * (LONG - len(row)) for row in rows])
        a = after(x)
        way.zero_grad()
        (-(chances(m, x) * a).sum() / a.sum()).backward()
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def answer(m: Model, qs: list[list[int]], seed: int = 0, warmth: float = 1.0) -> torch.Tensor:
    g = torch.Generator().manual_seed(seed)
    x = torch.tensor([[3 + d for d in q] + [1] for q in qs])
    for _ in range(LONG - DIGITS - 1):
        x = torch.cat([x, torch.multinomial((m(x)[:, -1] / warmth).softmax(1), 1, generator=g)], 1)
    inside = after(x) | (torch.arange(LONG) <= DIGITS)
    return x * inside
```

```python
def final(row: list[int]) -> int | None:
    """The digit after the word "so", or None if there is no proper answer."""
    rest = row[DIGITS + 1 :]
    if 2 in rest:
        i = rest.index(2)
        if i + 2 < len(rest) + 1 and i + 1 < len(rest) and rest[i + 1] >= 3 and rest[i + 2 : i + 3] in ([0], []):
            return rest[i + 1] - 3
    return None
```

```python
def reward(m: Model, steps: int = 60, group: int = 8, questions: int = 24, rate: float = 0.0007, seed: int = 0) -> tuple[Model, list[tuple[float, float]]]:
    """Each question is answered eight times. Only the final digit is checked: one point if it is right. Whoever is better than their group becomes likelier.
    Nobody says that it has to think."""
    m, r = copy.deepcopy(m), random.Random(seed)
    way, history = torch.optim.AdamW(m.parameters(), rate, weight_decay=0.0), []
    for i in range(steps):
        qs = [question(r) for _ in range(questions)]
        x = answer(m, [q for q in qs for _ in range(group)], seed + i)
        won = torch.tensor([float(final(row) == solution(qs[k // group])) for k, row in enumerate(x.tolist())]).view(questions, group)
        better = ((won - won.mean(1, keepdim=True)) / (won.std(1, keepdim=True) + 0.1)).flatten()
        a = after(x)
        way.zero_grad()
        (-(better * (chances(m, x) * a).sum(1))).mean().backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        history.append((won.mean().item(), (x[:, DIGITS + 1] != 2).float().mean().item()))
    return m, history
```

```python
def vote(m: Model, times: int, n: int = 300) -> float:
    """Answers each question several times, and takes the most frequent answer."""
    r = random.Random(98)
    qs = [question(r) for _ in range(n)]
    said = [final(row) for row in answer(m, [q for q in qs for _ in range(times)], 98).tolist()]
    groups = [[a for a in said[i * times : (i + 1) * times] if a is not None] for i in range(n)]
    return sum(bool(g) and max(set(g), key=g.count) == solution(q) for g, q in zip(groups, qs, strict=True)) / n
```

| File | What is in it |
| --- | --- |
| [think.py](think.py) | Thinking before answering, and rewards for right answers: a small model discovers that notes are worth it. |
| [demo.py](demo.py) | Follows a small model that is asked for the last digit of a sum, and discovers thinking. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_think.py](test_think.py) | Tests of thinking and rewards. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Rewarding the notes | Then it writes notes that look good. Reward only what can be checked. |
| A model that is never right | Then there is never a reward, and it learns nothing. It has to succeed at least sometimes. |
| Believing every note | The notes are useful, but they do not always show what really led to the answer |

## When to use it, and when not

- **Yes:** Sums, programs, puzzles: everything where a result can be checked
- **No:** Simple questions: there, thinking only costs time

## Try it yourself

1. Which notes belong to 3, 4, 1, if only the last digit counts?

   <details><summary>Answer</summary>

   3 + 4 = 7, and 7 + 1 = 8. So: 7, 8.

   </details>

2. Of eight answers to one question, all are right. What does the model learn from it?

   <details><summary>Answer</summary>

   Nothing. Nobody was better than the others.

   </details>

3. Why does asking several times help?

   <details><summary>Answer</summary>

   Wrong answers are scattered, but the right ones are all the same.

   </details>

## Sources

- Wei and others, *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*, 2022; Shao and others, *DeepSeekMath*, 2024; DeepSeek-AI, *Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*, 2025.

---

Large language models. [All projects](../../index.md)
