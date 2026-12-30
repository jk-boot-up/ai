# Encoder Model

**The ___ eats bones in the house. Whoever can fill such gaps has understood something about the world.**

> **Needs a bigger machine.** The best-known encoder was trained on all of Wikipedia and thousands of books, for four days on special chips. The plan is the one used here. Ready-made ones can be used on any computer.

![the text itself is the answer](docs/images/fill-in-the-gap.svg)

Do you remember exercises with gaps at school? A network can learn a language from nothing else. And nobody has to prepare any answers, for the text itself is the answer.

An encoder may look in both directions. It does not write, but it understands. That is why it works in search engines, and wherever texts are sorted.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 11 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **encoder** | reads a whole text, in both directions |
| **masked language model** | learns by filling gaps |
| **self-supervised** | the answers come from the text itself, and not from people |
| **contextual embedding** | a row of numbers for a word in this sentence |
| **fine-tuning** | training a finished model a little further for a special task |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers | O(n² · d) | O(n² · d) | O(n² · d) |
| Space | O(n · d) | O(n²) | O(n²) |
| Right about a gap | the sentence gives it away: always | several words fit: the most frequent | nothing gives it away: guessing |

## The code

From [missing.py](missing.py):

```python
def sentence(r: random.Random) -> list[str]:
    """Which food and which sound belong to an animal is never explained. It only shows in the sentences."""
    a = r.choice(list(ANIMALS))
    food, sound = ANIMALS[a]
    place = r.choice(["garden", "house", "barn"])
    return r.choice([
        ["the", a, r.choice(["eats", "likes"]), food, "in", "the", place],
        ["the", a, "often", sound, r.choice(["loudly", "softly"]), "in", "the", place],
        ["in", "the", place, "a", a, sound, "and", "eats", food],
        ["it", "always", "eats", food, "and", sound, "very", r.choice(["loudly", "softly"])],
    ])
```

```python
def with_gaps(x: torch.Tensor, share: float, g: torch.Generator) -> tuple[torch.Tensor, torch.Tensor]:
    """Covers up some of the words. The answers are only asked for there; everywhere else stands -100."""
    gap = (torch.rand(x.shape, generator=g) < share) & (x != 0)
    return torch.where(gap, NUMBER["<gap>"], x), torch.where(gap, x, -100)
```

```python
class Encoder(nn.Module):
    """Blocks that look in both directions. With `only_back`, they may only look to the left, as a comparison."""

    def __init__(self, size: int = 64, floors: int = 2, only_back: bool = False, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places, self.only_back = nn.Embedding(len(WORDS), size, padding_idx=0), nn.Embedding(LONG, size), only_back
        layer = nn.TransformerEncoderLayer(size, 4, 2 * size, dropout=0.0, activation="gelu", batch_first=True, norm_first=True)
        self.blocks = nn.TransformerEncoder(layer, floors, nn.LayerNorm(size), enable_nested_tensor=False)
        self.guess = nn.Linear(size, len(WORDS))

    def meaning(self, x: torch.Tensor) -> torch.Tensor:
        """One row of numbers for each word, which knows the whole sentence."""
        t = x.shape[1]
        cover = torch.ones(t, t, dtype=torch.bool).triu(1) if self.only_back else None
        return self.blocks(self.words(x) + self.places(torch.arange(t)), mask=cover, src_key_padding_mask=x == 0)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.guess(self.meaning(x))
```

```python
def learn(net: Encoder, steps: int = 400, share: float = 0.25, rate: float = 0.003, seed: int = 0) -> list[float]:
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        x, y = with_gaps(table([sentence(r) for _ in range(64)]), share, g)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x).flatten(0, 1), y.flatten(), ignore_index=-100)
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history
```

```python
@torch.no_grad()
def fill(net: Encoder, text: str, k: int = 3) -> list[tuple[str, float]]:
    """The most likely words for the first gap in the text, which is written as ___."""
    s = [w.replace("___", "<gap>") for w in text.split()]
    p = net(table([s]))[0, s.index("<gap>")].softmax(0).topk(k)
    return [(WORDS[i], v) for v, i in zip(p.values.tolist(), p.indices.tolist(), strict=True)]
```

```python
@torch.no_grad()
def right(net: Encoder, kind: int, n: int = 400, seed: int = 1) -> float:
    """Covers up one word: the animal (kind 0), its food (1) or its sound (2). Only in sentences in which something else gives it away."""
    r, xs, ys, at = random.Random(seed), [], [], []
    sets = [set(ANIMALS), {f for f, _ in ANIMALS.values()}, {s for _, s in ANIMALS.values()}]
    while len(xs) < n:
        s = sentence(r)
        place = [i for i, w in enumerate(s) if w in sets[kind]]
        if place:
            i = place[0]
            ys.append(NUMBER[s[i]])
            at.append(i)
            xs.append([*s[:i], "<gap>", *s[i + 1 :]])
    out = net(table(xs))[torch.arange(n), torch.tensor(at)].argmax(1)
    return (out == torch.tensor(ys)).float().mean().item()
```

| File | What is in it |
| --- | --- |
| [missing.py](missing.py) | Fills in missing words. An encoder may look in both directions, and learns a language only by filling gaps. |
| [demo.py](demo.py) | Follows a network that learns about animals only by filling gaps in sentences. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_missing.py](test_missing.py) | Tests of the gaps and the encoder. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Asking about all words, and not only about the gaps | Then it learns to copy what stands there |
| Too many gaps | If hardly anything is left, nobody can guess it. About one in seven is usual, and one in four here. |
| Using it for writing | It is made for reading. For writing, there is the next project. |

## When to use it, and when not

- **Yes:** Sorting texts, searching, finding names, comparing meanings
- **No:** Writing longer texts

## Try it yourself

1. The cat eats milk in the ___. Which words fit, and how sure can one be?

   <details><summary>Answer</summary>

   House, barn and garden: about a third each.

   </details>

2. Why is it sometimes impossible to guess the food if one only looks to the left?

   <details><summary>Answer</summary>

   In "it always eats ___ and barks", the clue comes later.

   </details>

3. Who wrote the answers for the training?

   <details><summary>Answer</summary>

   Nobody. They are the words that were covered up.

   </details>

## Sources

- Devlin and others, *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*, 2019.

---

Transformers. [All projects](../../index.md)
