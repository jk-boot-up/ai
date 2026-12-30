# State-Space Models with PyTorch

**Whoever writes everything down soon has a full note. Whoever chooses can read for ever.**

![with small talk, the door stays shut](docs/images/and-now-a-longer-diary.svg)

A small note that changes with every word: that is quick, but there is not much room on it. So it matters what you put down.

Here, two readers get a diary full of small talk. Only three things in it are important. One of them notes everything, and the other one decides for each word how much it is worth.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 38 seconds and about 870 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **selective state space** | each word decides how much is kept and how much comes in |
| **Mamba** | the best-known model of this kind |
| **gate** | the little door through which something gets into the note |
| **streaming** | reading in parts, without starting again |
| **hybrid model** | some floors with notes, and some that look back |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the next word, note of s numbers | O(s) | O(s) | O(s) |
| Space after n words | O(s) | O(s) | O(s); a transformer needs O(n · s) |
| Right with long texts | all, if it chooses well | most | hardly any, if everything is noted |

## The code

From [notes.py](notes.py):

```python
def diary(n: int, length: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Long texts full of small talk (words 8-15). Three times, something important is said (words 0-7), and right before it a bell rings (word 16).
    The answer is the three important words, in order. Some of the words 0-7 also occur without a bell; these do not count."""
    g = torch.Generator().manual_seed(seed)
    x = torch.randint(0, 16, (n, length), generator=g)
    at = (torch.rand(n, length // 2 - 1, generator=g).argsort(1)[:, :3].sort(1).values) * 2
    y = torch.randint(0, 8, (n, 3), generator=g)
    x.scatter_(1, at, 16)
    x.scatter_(1, at + 1, y)
    return x, y
```

```python
class Notes(nn.Module):
    """`size` numbers of note for each channel. If it is `choosy`, every word decides for itself how much of the old is kept, and how much of it comes in."""

    def __init__(self, width: int, choosy: bool) -> None:
        super().__init__()
        self.choosy = choosy
        self.speed = nn.Parameter(torch.linspace(-6, 1, width))          # from very slow to very fast forgetting
        self.gate = nn.Linear(width, width)
        self.into, self.out = nn.Linear(width, width), nn.Linear(width, width)
        nn.init.constant_(self.gate.bias, 0.0)

    def forward(self, x: torch.Tensor, h: torch.Tensor | None = None) -> tuple[torch.Tensor, torch.Tensor]:
        """Reads word by word. The note h is all that is handed on."""
        h = torch.zeros(len(x), x.shape[2]) if h is None else h
        fast = nn.functional.softplus(self.speed + self.gate(x)) if self.choosy else nn.functional.softplus(self.speed).expand_as(x)
        keep, new, seen = (-fast).exp(), self.into(x), []
        for t in range(x.shape[1]):
            h = keep[:, t] * h + (1 - keep[:, t]) * new[:, t]
            seen.append(h)
        return self.out(torch.stack(seen, 1)), h
```

```python
class Reader(nn.Module):
    """Two floors. Each sees the word and the one before, and then takes notes."""

    def __init__(self, choosy: bool = True, width: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words = nn.Embedding(17, width)
        self.pair = nn.ModuleList(nn.Linear(2 * width, width) for _ in range(2))
        self.notes = nn.ModuleList(Notes(width, choosy) for _ in range(2))
        self.tidy = nn.ModuleList(nn.LayerNorm(width) for _ in range(2))
        self.answer = nn.Sequential(nn.LayerNorm(width), nn.Linear(width, width), nn.GELU(), nn.Linear(width, 24))

    def forward(self, x: torch.Tensor, state: list | None = None) -> tuple[torch.Tensor, list]:
        """`state` holds everything from earlier: the last word and the note of each floor. So a text can be read in several parts."""
        h, new = self.words(x), []
        for i in range(2):
            z = self.tidy[i](h)
            last, note = state[i] if state else (torch.zeros(len(x), 1, z.shape[2]), None)
            both = torch.cat([z, torch.cat([last, z[:, :-1]], 1)], 2)
            out, note = self.notes[i](nn.functional.gelu(self.pair[i](both)), note)
            new.append((z[:, -1:], note))
            h = h + out
        return self.answer(h[:, -1]).view(-1, 3, 8), new
```

```python
def learn(m: Reader, steps: int = 500, length: int = 24, rate: float = 0.004) -> None:
    way = torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = diary(64, length, seed=1000 + i)
        way.zero_grad()
        nn.functional.cross_entropy(m(x)[0].flatten(0, 1), y.flatten()).backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(m: Reader, length: int, n: int = 300) -> float:
    x, y = diary(n, length, seed=1)
    return (m(x)[0].argmax(2) == y).float().mean().item()
```

```python
def size_of_notes(state: list) -> int:
    return sum(a[0].numel() + b[0].numel() for a, b in state)
```

| File | What is in it |
| --- | --- |
| [notes.py](notes.py) | A reader that decides what is worth a note, with PyTorch: a selective state-space model against looking back. |
| [demo.py](demo.py) | Follows two readers with a diary full of small talk: one notes everything, and the other one chooses. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_notes.py](test_notes.py) | Tests of the choosy reader. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Testing only as long as in training | There, both look equally good. The difference shows only with longer texts. |
| Reading in parts and forgetting the last word | Not only the note, but also the word before has to be handed over |
| Using it for exact quotations | The note is small. For those, combine it with looking back. |

## When to use it, and when not

- **Yes:** Long rows, small devices, and everything that comes in bit by bit
- **No:** If many exact details from far back are needed

## Try it yourself

1. The note has 256 numbers after 24 words. How many after a million words?

   <details><summary>Answer</summary>

   256. It never grows.

   </details>

2. What does the gate have to do with small talk?

   <details><summary>Answer</summary>

   Keep the old completely, and let nothing new in.

   </details>

3. Guessing among 8 words is right 12.5% of the time. What does 15% mean, then?

   <details><summary>Answer</summary>

   It has forgotten nearly everything.

   </details>

## Sources

- Gu and Dao, *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*, 2023.

## The same, written in another way

- [06-state-space-models-v1](../06-state-space-models-v1): by hand

---

Large language models. [All projects](../../index.md)
