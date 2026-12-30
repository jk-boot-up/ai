# Recurrent Network with PyTorch

**It reads names letter by letter, and knows whether it is a flower or a stone. Then it invents its own.**

![it reads its own letters and goes on](docs/images/now-it-invents-names.svg)

A network with a memory can read anything that comes in a row, also letters. Here it sorts names, and names have different lengths. For that, the library has a neat solution.

Then we turn it round: the network guesses the next letter, again and again, and so it invents names that have never existed.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **padding** | short names are filled up, so that all fit into one table |
| **packed sequence** | tells the network where each name really ends |
| **character model** | reads and writes letters, not words |
| **teacher forcing** | while learning, it sees the right letters before each place |
| **sampling** | drawing the next letter by its chance |
| **temperature** | how much courage it has |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a handful, n letters each, memory m | O(n · m²) | O(n · m²) | O(longest · m²) |
| Space for learning | O(n · m) | O(n · m) | O(longest · m) |
| Can it work in parallel? | over the handful: yes | over the letters: no | one letter must wait for the other |

## The code

From [reader.py](reader.py):

```python
class Sorter(nn.Module):
    """Reads a name letter by letter, and decides at the end what it is."""

    def __init__(self, memory: int = 32, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters, self.reader, self.answer = nn.Embedding(27, 16, padding_idx=0), nn.RNN(16, memory, batch_first=True), nn.Linear(memory, 2)

    def forward(self, words: list[str]) -> torch.Tensor:
        """Short names are filled up with dots, but the reader stops where each name really ends."""
        x = pad_sequence([numbers(w) for w in words], batch_first=True)
        packed = pack_padded_sequence(self.letters(x), torch.tensor([len(w) for w in words]), batch_first=True, enforce_sorted=False)
        return self.answer(self.reader(packed)[1][0])
```

```python
class Writer(nn.Module):
    """Guesses the next letter after every letter. A dot is the beginning and the end."""

    def __init__(self, memory: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters, self.reader, self.answer = nn.Embedding(27, 16), nn.RNN(16, memory, batch_first=True), nn.Linear(memory, 27)

    def forward(self, x: torch.Tensor, h: torch.Tensor | None = None) -> tuple[torch.Tensor, torch.Tensor]:
        out, h = self.reader(self.letters(x), h)
        return self.answer(out), h

    def loss(self, words: list[str]) -> torch.Tensor:
        x = pad_sequence([numbers("." + w) for w in words], batch_first=True)
        y = pad_sequence([numbers(w + ".") for w in words], batch_first=True, padding_value=-100)
        return nn.functional.cross_entropy(self(x)[0].transpose(1, 2), y, ignore_index=-100)

    @torch.no_grad()
    def invent(self, g: torch.Generator, courage: float = 0.8, longest: int = 15) -> str:
        """Its own guess becomes the next thing that it reads."""
        word, x, h = "", torch.zeros(1, 1, dtype=torch.long), None
        for _ in range(longest):
            out, h = self(x, h)
            x = torch.multinomial((out[0, -1] / courage).softmax(0), 1, generator=g)[None]
            if x.item() == 0:
                break
            word += LETTERS[x.item()]
        return word
```

```python
def names(n: int, seed: int) -> list[tuple[str, int]]:
    """Invented names of flowers and stones. They sound different, but the endings are the same for both."""
    r, out = random.Random(seed), []
    for i in range(n):
        k = KINDS[i % 2]
        out.append((r.choice(STARTS[k]) + r.choice(MIDDLES[k]) + r.choice(ENDS), i % 2))
    return out
```

```python
def learn(net: nn.Module, words: list, loss, rounds: int = 15, rate: float = 0.005, seed: int = 0) -> list[float]:
    way, r, history = torch.optim.Adam(net.parameters(), rate), random.Random(seed), []
    for _ in range(rounds):
        mixed, total = r.sample(words, len(words)), 0.0
        for i in range(0, len(mixed), 32):
            way.zero_grad()
            wrong = loss(mixed[i : i + 32])
            wrong.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            way.step()
            total += wrong.item() * len(mixed[i : i + 32])
        history.append(total / len(words))
    return history
```

| File | What is in it |
| --- | --- |
| [reader.py](reader.py) | A network with a memory in PyTorch: reads names letter by letter, whole handfuls of different length at once, and invents new ones. |
| [demo.py](demo.py) | Follows a network that reads names of flowers and stones letter by letter, and then invents its own. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_reader.py](test_reader.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The answer is taken after the filling | Then the network has read dots and forgotten the name. Pack the names. |
| The filling counts when learning | Leave it out, with `ignore_index` |
| Forgetting the sign for the end | Then it never stops writing |

## When to use it, and when not

- **Yes:** Short things in a row: names, codes, small signals
- **No:** Long texts, and everything that has to be fast on a graphics chip

## Try it yourself

1. Five names have 5, 5, 6, 8 and 10 letters. How many places are filled with dots?

   <details><summary>Answer</summary>

   50 - 34 = 16.

   </details>

2. Why does the writer need a sign at the beginning?

   <details><summary>Answer</summary>

   So that it has something to read before the first letter.

   </details>

3. What happens with very little courage?

   <details><summary>Answer</summary>

   It always writes the same, most likely name.

   </details>

## Sources

- Graves, *Generating Sequences With Recurrent Neural Networks*, 2013; the names are invented.

## The same, written in another way

- [04-recurrent-network-v1](../04-recurrent-network-v1): by hand

---

Words and sequences. [All projects](../../index.md)
