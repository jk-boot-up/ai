# Instruction Tuning

**After reading, a model knows a lot. But if you ask it something, it just goes on chatting. It has to learn what a question is.**

> **Needs a bigger machine.** For a model with 7 billion weights, one graphics chip with 24 GB is enough, if you only train a small add-on.

![it has understood what a question is](docs/images/people-it-was-never-asked-about.svg)

A freshly trained language model does only one thing: it goes on with a text. If you ask it a question, you may get another question back.

So a second, much shorter training follows. It gets examples of questions and good answers. Here, you see how thirty examples turn a chatterbox into something that answers, even about people it was never asked about.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 27 seconds and about 350 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **base model** | a model that only goes on with texts |
| **instruction tuning** | a short training with questions and good answers |
| **supervised fine-tuning** | another name for it |
| **loss masking** | only the answer is graded, and not the question |
| **chat template** | fixed signs that show where a question ends and an answer begins |
| **generalisation** | it also works for questions that it has never seen |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the lessons, s steps, w weights | O(s · w) | O(s · w) | O(s · w) |
| Examples needed | a few dozen, if it already knows everything | a few thousand good ones | no number helps, if it lacks the knowledge |
| Space | O(w) | O(w) | O(w) |

## The code

From [answer.py](answer.py):

```python
def books(n: int, seed: int = 0) -> list[str]:
    """Plain sentences about people, six in a row. There is not a single question in them."""
    r = random.Random(seed)
    out = []
    for _ in range(n):
        lines = []
        for _ in range(6):
            name, kind = r.choice(NAMES), r.choice(list(FACTS))
            lines.append(r.choice(SAYS[kind]).format(n=name, v=WHO[name][kind]))
        out.append(" ".join(lines))
    return out
```

```python
def lessons(names: list[str]) -> list[tuple[str, str]]:
    """Questions and good answers, but only about these people."""
    return [(ASKS[k].format(n=n), f"{WHO[n][k]} <end>") for n in names for k in FACTS]
```

```python
class Model(nn.Module):
    def __init__(self, size: int = 64, floors: int = 2, heads: int = 4, longest: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(len(WORDS), size, padding_idx=0), nn.Embedding(longest, size)
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(size, heads, 4 * size, 0.0, "gelu", batch_first=True, norm_first=True) for _ in range(floors))
        self.out = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, len(WORDS)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        t = x.shape[1]
        cover = torch.ones(t, t, dtype=torch.bool).triu(1)
        h = self.words(x) + self.places(torch.arange(t))
        for b in self.blocks:
            h = b(h, src_mask=cover)
        return self.out(h)
```

```python
def read(m: Model, texts: list[str], steps: int = 400, rate: float = 0.004, seed: int = 0) -> float:
    """Pretraining: guess every next word."""
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    rows = [ids(t) for t in texts]
    for _ in range(steps):
        part = [r.choice(rows) for _ in range(48)]
        cut = r.randrange(10)                            # begin somewhere, so that every fact occurs at every place
        x = torch.tensor([p[cut : cut + 21] for p in part])
        way.zero_grad()
        loss = nn.functional.cross_entropy(m(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        way.step()
        plan.step()
    return loss.item()
```

```python
def teach(m: Model, pairs: list[tuple[str, str]], texts: list[str], steps: int = 120, rate: float = 0.0005, seed: int = 0) -> float:
    """Instruction tuning: only the answer is asked for, and not the question. In between, it goes on reading a little, so that it forgets nothing."""
    r, way = random.Random(seed), torch.optim.AdamW(m.parameters(), rate)
    rows = [ids(t) for t in texts]
    for _ in range(steps):
        part = r.choices(pairs, k=24)
        x = [ids(q) + ids(a) for q, a in part]
        long = max(map(len, x))
        want = [[-100] * (len(ids(q)) - 1) + ids(a) + [-100] * (long - len(row)) for (q, a), row in zip(part, x, strict=True)]
        x = torch.tensor([row + [0] * (long - len(row)) for row in x])
        y = torch.tensor([w[: long - 1] + [-100] * (long - 1 - len(w)) for w in want])
        book = torch.tensor([r.choice(rows)[:21] for _ in range(24)])
        way.zero_grad()
        loss = nn.functional.cross_entropy(m(x[:, :-1]).flatten(0, 1), y.flatten(), ignore_index=-100)
        (loss + nn.functional.cross_entropy(m(book[:, :-1]).flatten(0, 1), book[:, 1:].flatten())).backward()
        way.step()
    return loss.item()
```

```python
@torch.no_grad()
def go_on(m: Model, text: str, more: int = 8) -> str:
    """Always the likeliest next word, until it says that it is finished."""
    x = ids(text)
    out = []
    for _ in range(more):
        w = int(m(torch.tensor([x]))[0, -1].argmax())
        if WORDS[w] == "<end>":
            break
        x, out = [*x, w], [*out, WORDS[w]]
    return " ".join(out)
```

```python
def right(m: Model, names: list[str]) -> float:
    """The share of questions about these people that are answered with exactly the right word."""
    pairs = lessons(names)
    return sum(go_on(m, q) == a.replace(" <end>", "") for q, a in pairs) / len(pairs)
```

| File | What is in it |
| --- | --- |
| [answer.py](answer.py) | From finishing sentences to answering questions: a small model first reads about people, and then learns what a question is. |
| [demo.py](demo.py) | Follows a model that knows a lot, but does not know what a question is. |
| [test_answer.py](test_answer.py) | Tests of reading and answering. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Grading the question as well | It would then learn to ask, and not to answer |
| Teaching new facts in this way | It then learns to claim things that it does not know. Facts belong in the reading. |
| Many bad examples | A thousand good ones are better than a hundred thousand sloppy ones |
| Changing the signs later | In use, a question has to look exactly as in the lessons |

## When to use it, and when not

- **Yes:** To turn a base model into an assistant, or to teach it a certain form of answer
- **No:** To bring in knowledge that changes every day: look it up instead

## Try it yourself

1. Why is only the answer graded?

   <details><summary>Answer</summary>

   The question comes from people. The model does not have to be able to write it.

   </details>

2. What does <end> do?

   <details><summary>Answer</summary>

   The model says with it that the answer is finished. Without it, it would go on for ever.

   </details>

3. Without reading before, 11% are right about new people. Where does that come from?

   <details><summary>Answer</summary>

   From guessing. Each time, there are only six possible answers.

   </details>

## Sources

- Wei and others, *Finetuned Language Models are Zero-Shot Learners*, 2022; Ouyang and others, *Training Language Models to Follow Instructions with Human Feedback*, 2022; Zhou and others, *LIMA: Less Is More for Alignment*, 2023.

---

Large language models. [All projects](../../index.md)
