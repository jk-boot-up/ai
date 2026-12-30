# Choosing the Next Word with PyTorch

**One and the same model, but one, a hundred and sixty-five, or two hundred different stories. It only depends on the choice.**

![a little cool is often best](docs/images/warmer-and-warmer.svg)

By hand, we chose ingredients for a soup. Now a real little model writes stories, and we can count what the choice does to them.

There are two things that one would like to have: many different stories, and stories without mistakes. The warmth pulls in one direction, and cutting off in the other.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 29 seconds and about 480 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **temperature** | the warmth: how much of a chance unlikely words get |
| **diversity** | how many different texts there are |
| **quality** | how many of them are without a mistake |
| **nucleus** | the likely words that together make up the share |
| **seed** | a fixed start for the dice, so that the same text comes out again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one choice, m words | O(m) | O(m log m), because of the sorting | O(m log m) |
| Space for b texts | O(b · m) | O(b · m) | O(b · m) |
| Without a mistake | cold: all | medium: most | very warm: none |

## The code

From [writer.py](writer.py):

```python
def cut(points: torch.Tensor, warmth: float = 1.0, k: int = 0, share: float = 1.0) -> torch.Tensor:
    """Points become chances: first the warmth, then only the best k, and then only as many as make up the share. For many texts at once."""
    if warmth == 0:
        return nn.functional.one_hot(points.argmax(-1), points.shape[-1]).float()
    p = (points / warmth).softmax(-1)
    if k:
        p = torch.where(p >= p.topk(k, -1).values[..., -1:], p, 0)
    if share < 1:
        best, order = p.sort(-1, descending=True)
        before = best.cumsum(-1) - best                  # how much was already there before this word?
        best = torch.where(before < share * p.sum(-1, keepdim=True), best, 0)
        p = torch.zeros_like(p).scatter(-1, order, best)
    return p / p.sum(-1, keepdim=True)
```

```python
@torch.no_grad()
def write(net: Writer, start: str, many: int = 1, seed: int = 0, **how: float) -> list[str]:
    """Writes many stories at the same time, word by word."""
    g = torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[w] for w in start.split()]] * many)
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(cut(net(x)[:, -1], **how), 1, generator=g)], 1)
    return [" ".join(WORDS[i] for i in row).split(" <end>")[0] for row in x.tolist()]
```

```python
def mistakes(story: str) -> list[str]:
    """Reads a story like a strict teacher: who changes their name, who is a she and suddenly a he, and which animal makes the wrong sound?"""
    w, out = story.split(), []
    who, animals = {x for x in w if x in PEOPLE}, {x for x in w if x in ANIMALS}
    if len(who) != 1 or len(animals) != 1:
        return ["the people or the animals change"]
    if {x for x in w if x in ("he", "she")} - {PEOPLE[next(iter(who))]}:
        out.append("she and he are mixed up")
    if {x for x in w if x in ANIMALS.values()} != {ANIMALS[next(iter(animals))]}:
        out.append("the wrong sound")
    if len({x for x in w if x in PLACES}) > 1:
        out.append("the place changes")
    moods = {x for x in w if x in MOODS}
    if len(moods) > 1 or {x for x in w if x in MOODS.values()} - {MOODS[m] for m in moods}:
        out.append("the mood does not fit")
    if any(v in THINGS.values() and w[i + 2 : i + 3] and THINGS.get(w[i + 2]) != v for i, v in enumerate(w)):
        out.append("nobody can do that with it")
    if w[-1] != ".":
        out.append("it has no end")
    return out
```

```python
def learn(net: Writer, texts: list[str], steps: int = 500, handful: int = 32, rate: float = 0.004, seed: int = 0) -> list[float]:
    """Many stories at once. Shorter ones are filled up at the end, and nobody is asked about the filling."""
    rows = [[NUMBER[w] for w in t.split()] for t in texts]
    long = max(map(len, rows))
    x = torch.tensor([row + [NUMBER["<end>"]] * (long - len(row)) for row in rows])
    y = torch.tensor([row[1:] + [-100] * (long - len(row)) for row in rows])
    g = torch.Generator().manual_seed(seed)
    way, history = torch.optim.AdamW(net.parameters(), rate, weight_decay=0.01), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(rows), (handful,), generator=g)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x[i, :-1]).flatten(0, 1), y[i].flatten(), ignore_index=-100)
        loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        way.step()
        plan.step()
        history.append(loss.item())
    return history
```

| File | What is in it |
| --- | --- |
| [writer.py](writer.py) | Careful or adventurous writing with a real little model: how warm should it be, and how much nonsense may be left over? |
| [demo.py](demo.py) | Follows one and the same model while it writes coldly, warmly, and much too warmly. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_writer.py](test_writer.py) | Tests of cutting and writing. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Judging a model by one single warmth | It may only have been set badly |
| High warmth, and wondering about nonsense | Even a good model writes nonsense if you force it to |
| Not fixing the start of the dice in tests | Then every run gives something else |

## When to use it, and when not

- **Yes:** About half warmth together with a share of 90% is a good start
- **No:** High warmth for facts, programs or numbers

## Try it yourself

1. Why are all 100 stories the same with a warmth of 0?

   <details><summary>Answer</summary>

   There is no chance any more. It always takes the same path.

   </details>

2. After "in the", only one word makes up 90%. Why?

   <details><summary>Answer</summary>

   The place has already been mentioned, and it must be the same.

   </details>

3. At each of 30 words, the chance of nonsense is 5%. How many stories are without nonsense?

   <details><summary>Answer</summary>

   0.95 to the power of 30: about 21%.

   </details>

## Sources

- Holtzman and others, *The Curious Case of Neural Text Degeneration*, 2020.

## The same, written in another way

- [08-choosing-the-next-word-v1](../08-choosing-the-next-word-v1): by hand

---

Transformers. [All projects](../../index.md)
