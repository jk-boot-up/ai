# Attention with PyTorch

**Two interpreters translate the same sentences. One has to remember everything, and the other may look back.**

![the one who looks back does not get tired](docs/images/the-longer-the-clearer.svg)

An interpreter who may only listen once, and then has to say everything from memory, will fail with long sentences. If they have the text in front of them, they look at the right word each time.

Here both learn from the same sentences. The difference is dramatic, and you can watch the second one while it looks.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 14 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **cross-attention** | the writer looks at the notes of the reader |
| **alignment** | which word belongs to which |
| **mask** | nobody looks at the filling |
| **bottleneck** | the narrow place: one thought for a whole sentence |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n words in, k words out | O(n + k) without looking | O(n · k) with looking | O(n · k) |
| Space | one thought: O(m) | all notes: O(n · m) | O(n · m + n · k) |
| Long sentences | with looking: hardly any loss | one thought: worse with each word | one thought: nothing is right any more |

## The code

From [looking_back.py](looking_back.py):

```python
class Translator(nn.Module):
    """The reader keeps a note at each word. With `look`, the writer looks at all the notes before it writes a word."""

    def __init__(self, look: bool, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.look, self.size = look, size
        self.a, self.b = nn.Embedding(len(ENGLISH), 32, padding_idx=0), nn.Embedding(len(GERMAN), 32, padding_idx=0)
        self.reader, self.writer = nn.GRU(32, size // 2, batch_first=True, bidirectional=True), nn.GRU(32, size, batch_first=True)
        self.question, self.label = nn.Linear(size, size, bias=False), nn.Linear(size, size, bias=False)
        self.answer = nn.Linear(2 * size, len(GERMAN))

    def read(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        packed = nn.utils.rnn.pack_padded_sequence(self.a(x), (x > 0).sum(1), batch_first=True, enforce_sorted=False)
        notes, h = self.reader(packed)
        return nn.utils.rnn.pad_packed_sequence(notes, batch_first=True)[0], torch.cat([h[0], h[1]], 1)[None]

    def write_on(self, said: torch.Tensor, h: torch.Tensor, notes: torch.Tensor, there: torch.Tensor,
                 thought: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        out, h = self.writer(self.b(said), h)
        points = self.question(out) @ self.label(notes).transpose(1, 2) / self.size**0.5
        shares = points.masked_fill(~there[:, None], -torch.inf).softmax(2)          # nobody looks at the filling
        seen = shares @ notes if self.look else thought[0][:, None].expand_as(out)
        return self.answer(torch.cat([out, seen], 2)), h, shares

    def loss(self, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
        notes, thought = self.read(x)
        out, _, _ = self.write_on(y[:, :-1], thought, notes, x > 0, thought)
        return nn.functional.cross_entropy(out.transpose(1, 2), y[:, 1:], ignore_index=0)

    @torch.no_grad()
    def translate(self, rows: list[list[str]], longest: int = 24) -> tuple[list[list[str]], torch.Tensor]:
        x = table(rows, ENGLISH)
        notes, thought = self.read(x)
        h, last, said, looks = thought, torch.ones(len(rows), 1, dtype=torch.long), [], []
        for _ in range(longest):
            z, h, s = self.write_on(last, h, notes, x > 0, thought)
            last = z.argmax(2)
            said.append(last)
            looks.append(s)
        out = [[GERMAN[i] for i in r] for r in torch.cat(said, 1).tolist()]
        return [r[: r.index(">")] if ">" in r else r for r in out], torch.cat(looks, 1)
```

```python
def learn(net: Translator, data: list[tuple[list[str], list[str]]], rounds: int = 6, rate: float = 0.006, seed: int = 0) -> list[float]:
    x, y = table([a for a, _ in data], ENGLISH), table([["<", *b, ">"] for _, b in data], GERMAN)
    way, g, history = torch.optim.Adam(net.parameters(), rate), torch.Generator().manual_seed(seed), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds * -(-len(x) // 64))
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
def right(net: Translator, data: list[tuple[list[str], list[str]]]) -> float:
    """The share of sentences in which every word is right."""
    said, _ = net.translate([a for a, _ in data])
    return sum(s == b for s, (_, b) in zip(said, data, strict=True)) / len(data)
```

```python
def sentence(r: random.Random, looks: int) -> tuple[list[str], list[str]]:
    """English and a simple German in which "today" and "often" come first, and then the verb. So the order is different."""
    a, b = (["the", *r.sample(LOOKS, looks), r.choice(THINGS)] for _ in range(2))
    verb, when = r.choice(DOES), r.choice(WHEN)
    return [*a, verb, *b, when], [WORDS[w] for w in [when, verb, *a, *b]]
```

| File | What is in it |
| --- | --- |
| [looking_back.py](looking_back.py) | A translator that may look back at every word, against one that must remember everything in a single thought. |
| [demo.py](demo.py) | Follows two translators. One reads the sentence once and must remember it, and the other may look back. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_looking_back.py](test_looking_back.py) | Tests of both translators. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Looking at the filling | Set its points to minus infinity, and its share is zero |
| Only testing short sentences | There, both are equally good, and you do not see the difference |
| Reading the shares as a full explanation | They show where it looks, not always why it decides |

## When to use it, and when not

- **Yes:** Translating, summing up, answering: whenever one text leads to another
- **No:** When the text is only two or three words long

## Try it yourself

1. The sentence has 8 words, and the translation has 8. How many looks are there?

   <details><summary>Answer</summary>

   64, because each new word looks at each old one.

   </details>

2. Why does the reader read from both sides?

   <details><summary>Answer</summary>

   So that each note also knows what comes after the word.

   </details>

3. What is right with 6% of the sentences?

   <details><summary>Answer</summary>

   Every single word. One mistake, and the sentence does not count.

   </details>

## Sources

- Bahdanau, Cho and Bengio, 2015; Luong, Pham and Manning, 2015. The small language is invented, with German words without their endings.

## The same, written in another way

- [07-attention-v1](../07-attention-v1): by hand

---

Words and sequences. [All projects](../../index.md)
