# Many Visitors at the Same Time

**Twelve guests, one small cook, and everybody gets a letter at every step. And what happens if somebody simply leaves?**

![eight at one table, and the same answers](docs/images/twelve-guests.svg)

By hand, we only calculated what would happen. Now a real model is at work: a tiny network that has learned a few recipes by heart, and writes them letter by letter. The visitors come while it is working, and nobody waits for anybody else.

You see how several visitors sit at one table, how the letters reach each of them at once, how a place becomes free if somebody leaves, and why it is polite to say no in good time.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 22 seconds and about 300 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **continuous batching** | after every step, whoever has finished gets up, and the next one sits down |
| **streaming** | each letter is sent on its way at once |
| **asynchronous** | waiting without keeping anybody else from working |
| **cancellation** | a visitor leaves, and their work is stopped |
| **back pressure** | saying no when the waiting room is full |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Steps for n visitors with answers of length m, and s seats | O(m), if everybody has a seat | O(n · m / s) | O(n · m), with one seat |
| Wait for the first letter | one step | a few steps | until a seat becomes free |
| Space | O(s) minds | O(s) minds | O(s) minds, and the waiting room |

We count steps, and not seconds, so that the numbers are the same on every computer. On a graphics chip, a step for eight visitors takes hardly longer than a step for one.

## The code

From [kitchen.py](kitchen.py):

```python
class Cook(nn.Module):
    """A tiny model that writes one letter after the other. What it has in mind for a visitor is one row of numbers."""

    def __init__(self, mind: int = 96) -> None:
        super().__init__()
        self.ask, self.see = nn.Embedding(len(ANSWERS), mind), nn.Embedding(len(LETTERS), 24)
        self.think, self.say = nn.GRUCell(24, mind), nn.Linear(mind, len(LETTERS))

    def forward(self, letter: torch.Tensor, mind: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        mind = self.think(self.see(letter), mind)
        return self.say(mind), mind
```

```python
def order(self, dish: str) -> Guest:
    if len(self.waiting) >= self.room:
        raise Full
    self.waiting.append(g := Guest(dish, self.steps))
    return g
```

```python
async def answer(self, dish: str) -> AsyncIterator[str]:
    """What a visitor sees: letters that drop in one by one. If they go away in the middle, their place becomes free."""
    g = self.order(dish)
    try:
        while (c := await g.post.get()) is not None:
            yield c
    finally:
        g.gone = True
```

```python
@torch.no_grad()
def step(self) -> None:
    """Whoever has gone gets up, whoever is waiting sits down, and then the model works for all of them in one go."""
    self.keep([not g.gone for g in self.table])
    self.waiting = [g for g in self.waiting if not g.gone]
    while self.waiting and len(self.table) < self.seats:
        self.table.append(g := self.waiting.pop(0))
        self.minds = torch.cat([self.minds, self.cook.ask.weight[list(ANSWERS).index(g.dish)][None]])
        self.letters = torch.cat([self.letters, torch.zeros(1, dtype=torch.long)])
    self.steps += 1
    if not self.table:
        return
    out, self.minds = self.cook(self.letters, self.minds)
    self.letters = out.argmax(1)
    for g, c in zip(self.table, self.letters.tolist(), strict=True):
        if c == 0 or len(g.text) > 150:
            g.done = self.steps
            g.post.put_nowait(None)
            continue
        g.first = self.steps if g.first < 0 else g.first
        g.text += LETTERS[c]
        g.post.put_nowait(LETTERS[c])
    self.keep([g.done < 0 for g in self.table])
```

```python
async def run(self) -> None:
    while True:
        self.step()
        await asyncio.sleep(0)  # let the visitors have a look at their post
```

```python
async def evening(cook: Cook, seats: int, orders: list[tuple[int, str]]) -> tuple[Kitchen, list[Guest]]:
    """Visitors arrive at certain steps, and all of them are served."""
    k, guests, line = Kitchen(cook, seats), [], sorted(orders, key=lambda o: o[0])
    while line or k.table or k.waiting:
        while line and line[0][0] <= k.steps:
            guests.append(k.order(line.pop(0)[1]))
        k.step()
        await asyncio.sleep(0)
    return k, guests
```

| File | What is in it |
| --- | --- |
| [kitchen.py](kitchen.py) | Many visitors at the same time, for real: a small model that serves everybody together, and sends each letter on its way at once. |
| [demo.py](demo.py) | Follows an evening in a kitchen that cooks for all of its guests at the same time. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_kitchen.py](test_kitchen.py) | Tests of the kitchen. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Going on although nobody is reading any more | People close windows all the time. Without a check, the model writes for empty chairs. |
| Letting the waiting room grow without end | In the end, everybody waits so long that nobody is satisfied |
| Mixing up the visitors | Each of them has their own row of numbers. If one gets up, all the rows have to move up correctly. |

## When to use it, and when not

- **Yes:** Whenever more than one person at a time talks to a model
- **No:** For work at night that nobody is waiting for. There, large groups of similar length are simpler.

## Try it yourself

1. With one seat, it takes 510 steps, and with eight, 123. Why not eight times fewer?

   <details><summary>Answer</summary>

   The guests come one after the other, and in the end, some seats stay empty while the longest answer is being finished.

   </details>

2. The cake guest leaves after 10 steps. When is the tea ready?

   <details><summary>Answer</summary>

   After 30 steps, and not after 129.

   </details>

3. Why is it better to turn somebody away than to let them wait?

   <details><summary>Answer</summary>

   They know at once where they stand, and can come back later. And the others are still served quickly.

   </details>

## Sources

- Yu and others, *Orca: A Distributed Serving System for Transformer-Based Generative Models*, 2022; the documentation of vLLM.

## The same, written in another way

- [04-batching-and-streaming-v1](../04-batching-and-streaming-v1): by hand

---

Running AI for real. [All projects](../../index.md)
