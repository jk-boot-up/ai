# Vision Language Model

**You hold a receipt in front of the camera, and ask: what did the tea cost? How can a network look and answer at the same time?**

> **Needs a bigger machine.** A finished open model of this kind with 2 to 3 billion weights runs in about 4 GB of memory. The large ones need a graphics chip with 24 GB or more.

![just as your eyes did](docs/images/ask-something.svg)

Modern assistants can look at a picture and answer questions about it. To do so, they cut it into small pieces, and treat these like words.

Here, a small transformer reads receipts, finds prices, and names the total. You also see how it learns to say: that is not on it. Without this, it would simply invent something.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 74 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **vision language model** | a model that sees and answers |
| **patch** | a small piece of the picture, which is treated like a word |
| **visual question answering** | answering questions about a picture |
| **hallucination** | an invented answer that sounds sure |
| **grounding** | sticking to what is really in the picture |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a picture with p pieces and q questions | O((p + q)²) | O((p + q)²) | O((p + q)²) |
| Space, w weights | O(w + (p + q)²) | the same | the same |
| Right answers | a clean picture: nearly all | a crumpled one: two thirds | hardly legible: guessed |

## The code

From [receipt.py](receipt.py):

```python
def write(rows: list[str]) -> torch.Tensor:
    """Writes six lines with six characters each, in letters of 3 by 5 dots."""
    paper = torch.zeros(LINES * 6, WIDE * 4)
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            paper[r * 6 : r * 6 + 5, c * 4 : c * 4 + 3] = torch.tensor([float(b) for b in LETTERS[ch]]).view(5, 3)
    return paper
```

```python
def receipts(n: int, seed: int = 0, noise: float = 0.25) -> tuple[torch.Tensor, torch.Tensor, list[list[str]]]:
    """Pictures of receipts, the right answers to all ten questions, and what is really written on them."""
    g = torch.Generator().manual_seed(seed)
    pictures, answers, texts = [], torch.full((n, len(ASKS)), NOT_THERE), []
    for i in range(n):
        many = int(torch.randint(2, 6, (), generator=g))
        what, cost = torch.randperm(len(GOODS), generator=g)[:many], torch.randint(1, 8, (many,), generator=g)
        answers[i, what], answers[i, 8], answers[i, 9] = cost, cost.sum(), many
        texts.append([f"{GOODS[w]}  {c}" for w, c in zip(what.tolist(), cost.tolist(), strict=True)] + [f"SUM {int(cost.sum()):>2}"])
        pictures.append(write(texts[-1]))
    x = torch.stack(pictures)
    return x + noise * torch.randn(x.shape, generator=g), answers, texts
```

```python
class Reader(nn.Module):
    """Cuts the picture into 36 little pieces. They stand in one row with the question, and everybody can look at everybody."""

    def __init__(self, size: int = 64, floors: int = 3, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.piece = nn.Sequential(nn.Linear(24, size), nn.GELU(), nn.Linear(size, size))
        self.line, self.column, self.ask = nn.Embedding(LINES, size), nn.Embedding(WIDE, size), nn.Embedding(len(ASKS), size)
        floor = nn.TransformerEncoderLayer(size, 4, 2 * size, 0.0, "gelu", batch_first=True, norm_first=True)
        self.floors = nn.TransformerEncoder(floor, floors, enable_nested_tensor=False)
        self.answer = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, NOT_THERE + 1))

    def forward(self, pictures: torch.Tensor, asks: torch.Tensor) -> torch.Tensor:
        """Several questions about each picture can be asked at the same time. They are not allowed to copy from each other."""
        pieces = pictures.view(-1, LINES, 6, WIDE, 4).transpose(2, 3).flatten(3)
        h = (self.piece(pieces) + self.line.weight[:, None] + self.column.weight).flatten(1, 2)
        many, n = asks.shape[1], asks.shape[1] + h.shape[1]
        cover = torch.zeros(n, n, dtype=torch.bool)
        cover[:, :many] = ~torch.eye(n, dtype=torch.bool)[:, :many]
        return self.answer(self.floors(torch.cat([self.ask(asks), h], 1), mask=cover)[:, :many])
```

```python
def learn(m: Reader, steps: int = 600, tricks: bool = True, rate: float = 0.003, seed: int = 0) -> None:
    """Without `tricks`, it is only asked about things that are really on the receipt."""
    x, a, _ = receipts(5000, 1000 + seed)
    a = a if tricks else a.masked_fill(a == NOT_THERE, -100)
    g, way, asks = torch.Generator().manual_seed(seed), torch.optim.AdamW(m.parameters(), rate), torch.arange(len(ASKS))
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(x), (48,), generator=g)
        way.zero_grad()
        nn.functional.cross_entropy(m(x[i], asks.expand(48, -1)).flatten(0, 1), a[i].flatten(), ignore_index=-100).backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(m: Reader, noise: float = 0.25, n: int = 400) -> dict[str, float]:
    """The share of right answers for each kind of question."""
    x, a, _ = receipts(n, 1, noise)
    ok = m(x, torch.arange(len(ASKS)).expand(n, -1)).argmax(2) == a
    there = a[:, :8] != NOT_THERE
    return {"price": ok[:, :8][there].float().mean().item(), "total": ok[:, 8].float().mean().item(),
            "how many": ok[:, 9].float().mean().item(), "not on it": ok[:, :8][~there].float().mean().item()}
```

```python
@torch.no_grad()
def reply(m: Reader, picture: torch.Tensor, ask: str) -> str:
    v = int(m(picture[None], torch.tensor([[ASKS.index(ask)]])).argmax())
    return "it is not on it" if v == NOT_THERE else str(v)
```

| File | What is in it |
| --- | --- |
| [receipt.py](receipt.py) | Asking questions about a receipt: a network sees a picture, hears a question, and answers. |
| [demo.py](demo.py) | Follows a receipt from the pocket into a network that answers questions. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_receipt.py](test_receipt.py) | Tests of the receipts. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Never asking about things that are missing | Then it invents an answer each time, and sounds very sure |
| A picture that is too small | Tiny writing disappears when it is made smaller. Cut out the important part, and ask about that. |
| Believing sums without checking them | Have it name the prices, and add them up yourself |

## When to use it, and when not

- **Yes:** Receipts, forms, diagrams, photos: always when you do not know the question beforehand
- **No:** If all pages look the same: then a simple text recognition is cheaper and safer

## Try it yourself

1. The picture has 36 pieces, and there are 10 questions. How long is the row?

   <details><summary>Answer</summary>

   46.

   </details>

2. Why may the questions not look at each other?

   <details><summary>Answer</summary>

   Otherwise, one could copy from another, and with a single question, it would be missing.

   </details>

3. What does it need to know in order to find the price of the tea?

   <details><summary>Answer</summary>

   In which line the tea stands, and what stands on the right in this line.

   </details>

## Sources

- Dosovitskiy and others, *An Image is Worth 16x16 Words*, 2021; Liu and others, *Visual Instruction Tuning*, 2023.

---

Hearing, seeing and speaking. [All projects](../../index.md)
