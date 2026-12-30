# Sequence to Sequence

**One network reads, and another writes. So "29 february 2024" becomes "2024-02-29", and one language becomes another.**

![listen to the end, then speak](docs/images/one-reads-and-one-writes.svg)

What goes in has a different length from what comes out, and the order is different as well. That is the case when translating, but also when summing up or answering.

The solution is two networks. The first one reads everything and has a thought. The second one starts with this thought and writes. Here they learn to tidy up dates.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 21 seconds and about 330 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **encoder** | the reader: turns a text into one thought |
| **decoder** | the writer: turns the thought into a new text |
| **context vector** | the thought: a fixed number of numbers |
| **teacher forcing** | while learning, the writer sees the right letters, not its own |
| **greedy decoding** | always take the most likely letter |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n letters in, k letters out | O(n + k) | O(n + k) | O(n + k) |
| Space of the thought | O(m), always the same | O(m) | O(m): too small for long texts |
| Chance that all k letters are right, each with p | p near 1: high | p to the power of k | one mistake spoils everything |

## The code

From [dates.py](dates.py):

```python
class Translator(nn.Module):
    """The reader presses everything into one thought. The writer begins with this thought, and writes letter by letter."""

    def __init__(self, size: int = 128, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters = nn.Embedding(len(LETTERS), 32, padding_idx=FILL)
        self.reader, self.writer = nn.GRU(32, size, batch_first=True), nn.GRU(32 + size, size, batch_first=True)
        self.answer = nn.Linear(size, len(LETTERS))

    def think(self, x: torch.Tensor) -> torch.Tensor:
        lengths = (x != FILL).sum(1)
        packed = nn.utils.rnn.pack_padded_sequence(self.letters(x), lengths, batch_first=True, enforce_sorted=False)
        return self.reader(packed)[1]

    def write_on(self, thought: torch.Tensor, said: torch.Tensor, h: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """The thought is handed to the writer again at every letter, so that it is not forgotten."""
        e = self.letters(said)
        out, h = self.writer(torch.cat([e, thought[0][:, None].expand(-1, e.shape[1], -1)], 2), h)
        return self.answer(out), h

    def loss(self, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
        """While learning, the writer sees the right letters before each place, even if it would have written others."""
        thought = self.think(x)
        out, _ = self.write_on(thought, y[:, :-1], thought)
        return nn.functional.cross_entropy(out.transpose(1, 2), y[:, 1:], ignore_index=FILL)

    @torch.no_grad()
    def translate(self, texts: list[str], longest: int = 12) -> list[str]:
        """In real use, it reads its own letters."""
        thought = self.think(numbers(texts))
        h, last, out = thought, torch.full((len(texts), 1), BEGIN), []
        for _ in range(longest):
            z, h = self.write_on(thought, last, h)
            last = z.argmax(2)
            out.append(last)
        return ["".join(LETTERS[i] for i in row).split(">")[0] for row in torch.cat(out, 1).tolist()]
```

```python
def ways(d: datetime.date) -> list[str]:
    """How people write a date."""
    m = MONTHS[d.month - 1]
    return [f"{d.day} {m} {d.year}", f"{m} {d.day}, {d.year}", f"{d.day}. {m[:3]} {d.year}", f"{m[:3]} {d.day} {d.year}", f"{d.day}.{d.month}.{d.year}"]
```

```python
def learn(net: Translator, data: list[tuple[str, str]], rounds: int = 8, rate: float = 0.004, seed: int = 0) -> list[float]:
    x, y = numbers([a for a, _ in data]), numbers([b for _, b in data], begin=True)
    way, g, history = torch.optim.Adam(net.parameters(), rate), torch.Generator().manual_seed(seed), []
    steps = rounds * -(-len(x) // 64)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(x), generator=g).split(64):
            way.zero_grad()
            loss = net.loss(x[part], y[part])
            loss.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            way.step()
            plan.step()
            total += loss.item() * len(part)
        history.append(total / len(x))
    return history
```

```python
def right(net: Translator, data: list[tuple[str, str]]) -> float:
    """Only if every single letter is right does a date count."""
    said = net.translate([a for a, _ in data])
    return sum(s == b for s, (_, b) in zip(said, data, strict=True)) / len(data)
```

| File | What is in it |
| --- | --- |
| [dates.py](dates.py) | One network reads a date, and another writes it anew: from any way of writing into one format. |
| [demo.py](demo.py) | Follows an office in which dates arrive in every possible form, and must all look the same. |
| [test_dates.py](test_dates.py) | Tests of the translator. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| While learning, the writer reads the letter that it should write | Shift by one place: it sees only what comes before |
| It never stops | It needs a sign for the end, and a limit |
| Counting single letters | A date with one wrong digit is a wrong date |

## When to use it, and when not

- **Yes:** Short things that have to be rewritten: dates, addresses, units
- **No:** Dates in real life: a small rule is safer. This is for understanding.

## Try it yourself

1. Every letter is right with 99%. How often are all 10 right?

   <details><summary>Answer</summary>

   0.99¹⁰ = 90%.

   </details>

2. What does the writer read first?

   <details><summary>Answer</summary>

   The sign for the beginning, and the thought of the reader.

   </details>

3. Why does it get "1 may 1850" wrong?

   <details><summary>Answer</summary>

   It has only seen years from 1950 on, and it does not know that it does not know.

   </details>

## Sources

- Sutskever, Vinyals and Le, *Sequence to Sequence Learning with Neural Networks*, 2014; Cho and others, 2014.

---

Words and sequences. [All projects](../../index.md)
