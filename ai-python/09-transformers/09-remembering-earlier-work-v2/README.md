# Remembering Earlier Work with PyTorch

**Fifty readers at once, and each with a long text. Then the notes need more room than the model itself.**

> **Needs a bigger machine.** A model with 32 bricks and 7 billion weights needs about 14,000 MB for itself, and for 50 users with long texts several times as much for the notes. For that, graphics chips with 80 GB and more are used. The small model here shows the same on any computer.

![the notes outgrow the model](docs/images/larger-than-the-model.svg)

The trick with the notes is simple. In practice, a new problem comes from it: space. With large models and many users, the notes can fill whole graphics chips.

So people have come up with ways to save: a notebook of a fixed size, notes that several heads share, and a common beginning for everybody.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 270 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **static cache** | a notebook whose size is fixed from the start |
| **grouped-query attention** | several questions share the same notes |
| **multi-query attention** | all questions share one set of notes |
| **batch** | several texts at the same time |
| **prefix caching** | the notes for the same beginning are used by everybody |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one more word, n before it | O(n · d + d²) | O(n · d + d²) | O(n · d + d²) |
| Space, b texts, f floors | one shared head: O(b · f · n · d / h) | O(b · f · n · d · s / h) | O(b · f · n · d) |
| The same beginning | read once | read once in a while | read again by everybody |

## The code

From [memory.py](memory.py):

```python
class Notebook:
    """Room for a fixed number of words is taken right at the start. So nothing has to be copied when a word is added."""

    def __init__(self, texts: int, heads: int, longest: int, size: int) -> None:
        self.k, self.v, self.n = torch.zeros(texts, heads, longest, size), torch.zeros(texts, heads, longest, size), 0

    def add(self, k: torch.Tensor, v: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        end = self.n + k.shape[2]
        self.k[:, :, self.n : end], self.v[:, :, self.n : end], self.n = k, v, end
        return self.k[:, :, :end], self.v[:, :, :end]
```

```python
class Block(nn.Module):
    """`shared` heads for labels and contents: several questions use the same notes."""

    def __init__(self, size: int, heads: int, shared: int) -> None:
        super().__init__()
        self.heads, self.shared, self.part = heads, shared, size // heads
        self.q, self.k, self.v = nn.Linear(size, size), nn.Linear(size, shared * self.part), nn.Linear(size, shared * self.part)
        self.mix, self.tidy1, self.tidy2 = nn.Linear(size, size), nn.LayerNorm(size), nn.LayerNorm(size)
        self.think = nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size))

    def forward(self, x: torch.Tensor, notes: Notebook | None = None) -> torch.Tensor:
        n, t, size = x.shape
        z = self.tidy1(x)
        q = self.q(z).view(n, t, self.heads, self.part).transpose(1, 2)
        k, v = (f(z).view(n, t, self.shared, self.part).transpose(1, 2) for f in (self.k, self.v))
        if notes:
            k, v = notes.add(k, v)
        k, v = (a.repeat_interleave(self.heads // self.shared, 1) for a in (k, v))
        seen = nn.functional.scaled_dot_product_attention(q, k, v, is_causal=t > 1)
        x = x + self.mix(seen.transpose(1, 2).reshape(n, t, size))
        return x + self.think(self.tidy2(x))
```

```python
class Model(nn.Module):
    def __init__(self, words: int = 100, size: int = 128, heads: int = 8, shared: int = 8, floors: int = 3, longest: int = 512, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(words, size), nn.Embedding(longest, size)
        self.blocks = nn.ModuleList(Block(size, heads, shared) for _ in range(floors))
        self.tidy, self.out = nn.LayerNorm(size), nn.Linear(size, words)

    def notebooks(self, texts: int) -> list[Notebook]:
        return [Notebook(texts, b.shared, self.longest, b.part) for b in self.blocks]

    def forward(self, x: torch.Tensor, notes: list[Notebook] | None = None) -> torch.Tensor:
        """With notes, `x` are only the new words, and their places begin after those that are already there."""
        start = notes[0].n if notes else 0
        h = self.words(x) + self.places(torch.arange(start, start + x.shape[1]))
        for i, b in enumerate(self.blocks):
            h = b(h, notes[i] if notes else None)
        return self.out(self.tidy(h[:, -1]))
```

```python
@torch.no_grad()
def write(m: Model, x: torch.Tensor, more: int, remember: bool = True) -> tuple[torch.Tensor, float]:
    """Writes `more` words for every text. Returns the texts and the seconds."""
    notes, new, began = m.notebooks(len(x)) if remember else None, x, time.perf_counter()
    for _ in range(more):
        new = m(new if remember else x, notes).argmax(1, keepdim=True)
        x = torch.cat([x, new], 1)
    return x, time.perf_counter() - began
```

```python
def megabytes(floors: int, shared: int, part: int, words: int, texts: int = 1, number: int = 2) -> float:
    """The size of all notes. `number` is how many bytes one number needs."""
    return 2 * floors * shared * part * words * texts * number / 1e6
```

| File | What is in it |
| --- | --- |
| [memory.py](memory.py) | Notes for many readers at once, with PyTorch: a fixed notebook, shared notes, and the size for large models. |
| [demo.py](demo.py) | Follows several texts that are written at the same time, and the notebook that goes with them. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_memory.py](test_memory.py) | Tests of the notebook. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Making the notebook larger with every word | Then everything is copied each time. Take the room right at the start. |
| Forgetting the notes when planning the memory | The model fits, and then the third user does not |
| Something changing at the beginning of every request, such as the time | Then the shared notes are useless. Put it at the end. |

## When to use it, and when not

- **Yes:** Whenever many people use a model, or texts are long
- **No:** Too few shared heads without a check: the quality may suffer a little

## Try it yourself

1. 32 heads share 8 sets of notes. How much room is saved?

   <details><summary>Answer</summary>

   Three quarters: a quarter remains.

   </details>

2. How much more room do twice as many words need?

   <details><summary>Answer</summary>

   Twice as much.

   </details>

3. Why should fixed instructions stand at the beginning, and not at the end?

   <details><summary>Answer</summary>

   Notes are only valid as long as everything before them is the same.

   </details>

## Sources

- Shazeer, *Fast Transformer Decoding: One Write-Head is All You Need*, 2019; Ainslie and others, *GQA*, 2023; Kwon and others, *Efficient Memory Management for Large Language Model Serving with PagedAttention*, 2023.

## The same, written in another way

- [09-remembering-earlier-work-v1](../09-remembering-earlier-work-v1): by hand

---

Transformers. [All projects](../../index.md)
