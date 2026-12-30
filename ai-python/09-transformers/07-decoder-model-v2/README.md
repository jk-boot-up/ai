# Decoder Model with PyTorch

**Children, animals, moods and places. Everything has to fit together. A strict teacher reads four hundred stories.**

> **Needs a bigger machine.** This model has about a hundred thousand weights. The large ones have more than a hundred billion, and are trained for months on thousands of graphics chips. A later project deals with how that works.

![the same plan, a million times smaller](docs/images/the-plan-of-the-large-ones.svg)

With the library, the plan of a language model fits on one page. It is the same as in the famous large ones, only with fewer and smaller bricks.

The stories are now more difficult: she or he, the right sound for each animal, and moods that fit. So we can count exactly which mistakes the model makes, and which it no longer makes.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 18 seconds and about 550 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **GPT** | the best-known family of models with this plan |
| **weight tying** | the same table for reading and for writing words |
| **padding** | filling up short stories, without asking about it |
| **evaluation** | checking the results by clear rules |
| **consistency** | everything in the story fits together |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a training step, n words, f floors | O(f · (n² · d + n · d²)) | the same | the same |
| Space | O(weights + n · d · f) | the same | O(weights + n² · f) |
| Stories without a mistake | after long training: nearly all | about nine out of ten | after a short training: none |

## The code

From [writer.py](writer.py):

```python
def tale(r: random.Random) -> str:
    """Three kinds of stories. Whoever wants to write them has to remember who is there, whether it is she or he, and what fits together."""
    n, a, p = r.choice(list(PEOPLE)), r.choice(list(ANIMALS)), r.choice(PLACES)
    (thing, did), (mood, showed) = r.choice(list(THINGS.items())), r.choice(list(MOODS.items()))
    he, sound = PEOPLE[n], ANIMALS[a]
    return r.choice([
        f"{n} was {mood} . {he} {showed} all day . then a {a} came along and {sound} . {n} gave the {a} a {thing} and {he} was not {mood} any more .",
        f"one day {n} went to the {p} . in the {p} {he} met a {a} . the {a} {sound} loudly . {he} {did} a {thing} and the {a} went home with {n} .",
        f"a {a} lived in the {p} . it {sound} every night . {n} could not sleep . {he} brought the {a} a {thing} . from then on the {a} never {sound} again .",
    ]) + " <end>"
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
class Block(nn.Module):
    def __init__(self, size: int, heads: int) -> None:
        super().__init__()
        self.heads = heads
        self.tidy1, self.tidy2 = nn.LayerNorm(size), nn.LayerNorm(size)
        self.qkv, self.mix = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size, bias=False)
        self.think = nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t, size = x.shape
        q, k, v = self.qkv(self.tidy1(x)).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        x = x + self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, size))
        return x + self.think(self.tidy2(x))
```

```python
class Writer(nn.Module):
    """The same building plan as a large language model, only much smaller."""

    def __init__(self, size: int = 64, floors: int = 2, heads: int = 4, longest: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(longest, size)
        self.blocks = nn.Sequential(*(Block(size, heads) for _ in range(floors)))
        self.tidy, self.out = nn.LayerNorm(size), nn.Linear(size, len(WORDS), bias=False)
        self.out.weight = self.words.weight              # the same table for reading and for writing
        nn.init.normal_(self.words.weight, 0, 0.05)
        nn.init.normal_(self.places.weight, 0, 0.05)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(self.tidy(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1])))))
```

```python
def learn(net: Writer, texts: list[str], steps: int = 700, handful: int = 32, rate: float = 0.004, seed: int = 0) -> list[float]:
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

```python
@torch.no_grad()
def write(net: Writer, start: str, many: int = 1, seed: int = 0) -> list[str]:
    """Writes many stories at the same time, word by word."""
    g = torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[w] for w in start.split()]] * many)
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(net(x)[:, -1].softmax(1), 1, generator=g)], 1)
    return [" ".join(WORDS[i] for i in row).split(" <end>")[0] for row in x.tolist()]
```

| File | What is in it |
| --- | --- |
| [writer.py](writer.py) | A tiny model that writes short stories, with PyTorch: more kinds of stories, and longer ones. |
| [demo.py](demo.py) | Follows a small language model that learns to write stories about children and animals. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_writer.py](test_writer.py) | Tests of the writer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the surprise | It hardly changes at the end, but the stories get much better. Read what it writes. |
| Asking about the filling | Then the model mainly learns to do nothing |
| Judging by one nice example | Let it write hundreds, and count |

## When to use it, and when not

- **Yes:** As a starting point for your own small language models
- **No:** If it has to be true: it only writes what is likely

## Try it yourself

1. The surprise falls only from 0.45 to 0.19. Why are the stories so much better?

   <details><summary>Answer</summary>

   A story has about 30 words. A small chance of a mistake at each one adds up.

   </details>

2. With 99% right words, how many stories of 30 words are without a mistake?

   <details><summary>Answer</summary>

   0.99 to the power of 30: about 74%.

   </details>

3. Why does the model use "she" for mia?

   <details><summary>Answer</summary>

   In all stories, it was like that. It has never seen anything else.

   </details>

## Sources

- Radford and others, *Language Models are Unsupervised Multitask Learners*, 2019; Eldan and Li, *TinyStories*, 2023.

## The same, written in another way

- [07-decoder-model-v1](../07-decoder-model-v1): by hand

---

Transformers. [All projects](../../index.md)
