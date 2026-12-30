# Distillation with PyTorch

**Two pupils read the same sixty stories. One learns them by heart. The other one can invent new ones.**

> **Needs a bigger machine.** Small models with one to eight billion weights are often taught by one that is a hundred times larger. The teacher needs several graphics chips for that, and the pupil only one.

![the one recites, the other one writes](docs/images/learned-by-heart.svg)

A small writer is to learn how to write stories. But there are only sixty of them. Is that enough?

From the book alone, it only learns to copy. With a large model beside it, which says at each word what else would have been possible, it learns to write. The number of good stories alone would not have shown the difference.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 27 seconds and about 610 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **distillation** | a small model learns from a large one |
| **next-word distribution** | the shares for all possible next words |
| **memorisation** | learning by heart |
| **held-out text** | stories that nobody has read |
| **student** | the pupil, a small model |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for each step, n words | O(n · (teacher + pupil)) | the same | the same |
| Time for writing | O(pupil) | O(pupil) | O(pupil) |
| New and good stories | nearly as many as the teacher | two thirds | hardly any, if it only learns by heart |

## The code

From [pupil.py](pupil.py):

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
def rows(texts: list[str]) -> tuple[torch.Tensor, torch.Tensor]:
    """Stories as numbers, and which places count."""
    r = [[NUMBER[w] for w in t.split()] for t in texts]
    long = max(map(len, r))
    x = torch.tensor([a + [NUMBER["<end>"]] * (long - len(a)) for a in r])
    return x, torch.tensor([[1.0] * (len(a) - 1) + [0.0] * (long - len(a)) for a in r])
```

```python
def learn(net: Writer, x: torch.Tensor, counts: torch.Tensor, steps: int, teacher: Writer | None = None,
          warmth: float = 1.0, rate: float = 0.005, seed: int = 0) -> Writer:
    """Without a teacher: guess the next word. With a teacher: have the same shares for all words as the teacher."""
    g, way = torch.Generator().manual_seed(seed), torch.optim.AdamW(net.parameters(), rate, weight_decay=0.01)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(x), (32,), generator=g)
        said = net(x[i, :-1])
        if teacher is None:
            loss = nn.functional.cross_entropy(said.flatten(0, 1), x[i, 1:].flatten(), reduction="none").view(len(i), -1)
        else:
            with torch.no_grad():
                want = (teacher(x[i, :-1]) / warmth).softmax(2)
            loss = -(want * (said / warmth).log_softmax(2)).sum(2) * warmth**2
        way.zero_grad()
        ((loss * counts[i]).sum() / counts[i].sum()).backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        way.step()
        plan.step()
    return net
```

```python
@torch.no_grad()
def write(net: Writer, many: int = 200, seed: int = 0) -> list[str]:
    """Writes many stories at the same time. How they begin is left to dice."""
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[tale(r).split()[0]]] for _ in range(many)])
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(net(x)[:, -1].softmax(1), 1, generator=g)], 1)
    return [" ".join(WORDS[i] for i in row).split(" <end>")[0] for row in x.tolist()]
```

```python
def good(net: Writer, book: list[str] = (), many: int = 300) -> tuple[float, float]:
    """The share of stories without a single mistake, and of those among them that are not simply copied from the book."""
    known, told = {t.replace(" <end>", "") for t in book}, [s for s in write(net, many) if not mistakes(s)]
    return len(told) / many, sum(s not in known for s in told) / many
```

```python
@torch.no_grad()
def surprise(net: Writer, x: torch.Tensor, counts: torch.Tensor) -> float:
    """How surprised is it by stories that it has never read?"""
    each = nn.functional.cross_entropy(net(x[:, :-1]).transpose(1, 2), x[:, 1:], reduction="none")
    return ((each * counts).sum() / counts.sum()).item()
```

| File | What is in it |
| --- | --- |
| [pupil.py](pupil.py) | A big teacher and a small pupil for stories, with PyTorch: the pupil learns what the teacher considers possible at every word. |
| [demo.py](demo.py) | Follows a small writer who learns from a big one. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pupil.py](test_pupil.py) | Tests of the small writer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Counting only the good stories | Copied ones are also good. Check whether they are new. |
| Too few different exercises | The teacher can only comment on what is put in front of it |
| Using the answers of others without permission | Many providers forbid training other models with them |

## When to use it, and when not

- **Yes:** For a quick, small model for one certain task
- **No:** If the small one has enough good texts of its own

## Try it yourself

1. 83% of the stories are good, and 9% are good and new. How many are copied?

   <details><summary>Answer</summary>

   74%.

   </details>

2. Why is the surprise at new stories the more honest measure?

   <details><summary>Answer</summary>

   What has been learned by heart does not help there.

   </details>

3. What does the teacher say after: one day Mia went to the?

   <details><summary>Answer</summary>

   Five places, each with about 20%.

   </details>

## Sources

- Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network*, 2015; Sanh and others, *DistilBERT*, 2019.

## The same, written in another way

- [14-distillation-v1](../14-distillation-v1): by hand

---

Large language models. [All projects](../../index.md)
