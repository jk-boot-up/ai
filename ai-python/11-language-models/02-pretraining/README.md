# Pretraining

**A model that knows nothing reads a real book, on this computer, from the first word on. What does it learn in half a minute?**

> **Needs a bigger machine.** A large model needs thousands of graphics chips for weeks, and some 15 trillion pieces of text. A medium one with 100 million weights can be trained in a few days on a single good graphics chip.

![both fall: it really learns something](docs/images/it-reads-and-reads.svg)

All large language models begin like this: with weights that are pure chance, and a very large pile of text.

Here, it happens on your own computer, with a real text: the manual that comes with every Python. It is a small book, and a small model. But you see everything that belongs to a real training.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 35 seconds and about 460 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **pretraining** | the long first training with a lot of text |
| **epoch** | once through the whole book |
| **learning rate schedule** | the pace: slow, fast, and slow again |
| **checkpoint** | a saved state, so that one can go on after a power cut |
| **gradient accumulation** | several small handfuls count as one large one |
| **overfitting** | it learns the book by heart, and not the language |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, s steps with b pieces, w weights | O(s · b · w) | O(s · b · w) | O(s · b · w) |
| Space | O(w + b) | O(3 · w), because of the two memories of the optimiser | O(3 · w + b · floors) |
| Surprise at a new text | falls steadily | falls slowly at the end | rises, if the book is too small |

## The code

From [train.py](train.py):

```python
def book() -> str:
    """About eighty chapters of the manual, which is part of every Python. Spaces at the beginning of lines are left out."""
    return "\n".join("\n".join(line.strip() for line in topics[k].splitlines()) for k in sorted(topics))
```

```python
def pieces(text: str, size: int = 1000) -> Tokenizer:
    t = Tokenizer(models.BPE())
    t.pre_tokenizer, t.decoder = pre_tokenizers.ByteLevel(add_prefix_space=False), decoders.ByteLevel()
    t.train_from_iterator([text], trainers.BpeTrainer(vocab_size=size, show_progress=False, initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    return t
```

```python
class Model(nn.Module):
    def __init__(self, words: int, size: int = 128, floors: int = 2, heads: int = 4, longest: int = 64, asleep: float = 0.1, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(words, size), nn.Embedding(longest, size)
        self.blocks = nn.Sequential(*(Block(size, heads, asleep) for _ in range(floors)))
        self.tidy, self.out = nn.LayerNorm(size), nn.Linear(size, words, bias=False)
        self.out.weight = self.words.weight
        for p in self.parameters():
            if p.dim() == 2:
                nn.init.normal_(p, 0, 0.03)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(self.tidy(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1])))))
```

```python
def pace(step: int, steps: int, fastest: float = 0.003, warm_up: int = 50) -> float:
    """Slowly at the beginning, then fast, and slower and slower towards the end."""
    if step < warm_up:
        return fastest * (step + 1) / warm_up
    return fastest * (0.05 + 0.95 * 0.5 * (1 + torch.tensor((step - warm_up) / (steps - warm_up) * torch.pi).cos().item()))
```

```python
class Training:
    """Everything that belongs to a training, so that it can be saved, and go on after a power cut."""

    def __init__(self, model: Model, text: torch.Tensor, steps: int, handful: int = 16, parts: int = 1) -> None:
        self.model, self.text, self.steps, self.handful, self.parts = model, text, steps, handful, parts
        self.way, self.step = torch.optim.AdamW(model.parameters(), weight_decay=0.05, betas=(0.9, 0.95)), 0
        self.dice = torch.Generator().manual_seed(0)

    def go(self, until: int) -> float:
        """Trains until this step, and returns the average surprise of the last fifty."""
        last = []
        self.model.train()
        while self.step < until:
            for g in self.way.param_groups:
                g["lr"] = pace(self.step, self.steps)
            self.way.zero_grad()
            total = 0.0
            for _ in range(self.parts):                    # several small handfuls count as one large one, if the memory is too small
                i = torch.randint(len(self.text) - self.model.longest - 1, (self.handful // self.parts, 1), generator=self.dice)
                part = self.text[i + torch.arange(self.model.longest + 1)]
                loss = nn.functional.cross_entropy(self.model(part[:, :-1]).flatten(0, 1), part[:, 1:].flatten()) / self.parts
                loss.backward()
                total += loss.item()
            nn.utils.clip_grad_norm_(self.model.parameters(), 1.0)
            self.way.step()
            self.step += 1
            last.append(total)
        return sum(last[-50:]) / max(len(last[-50:]), 1)

    def save(self, file: Path) -> None:
        torch.save({"model": self.model.state_dict(), "way": self.way.state_dict(), "step": self.step,
                    "dice": self.dice.get_state(), "chance": torch.get_rng_state()}, file)

    def load(self, file: Path) -> None:
        kept = torch.load(file, weights_only=True)
        self.model.load_state_dict(kept["model"])
        self.way.load_state_dict(kept["way"])
        self.step = kept["step"]
        self.dice.set_state(kept["dice"])
        torch.set_rng_state(kept["chance"])
```

```python
@torch.no_grad()
def surprise(model: Model, text: torch.Tensor, many: int = 60) -> float:
    """How surprised is it by a text that it has never read?"""
    model.eval()
    i = torch.linspace(0, len(text) - model.longest - 2, many).long()[:, None] + torch.arange(model.longest + 1)
    part = text[i]
    return nn.functional.cross_entropy(model(part[:, :-1]).flatten(0, 1), part[:, 1:].flatten()).item()
```

```python
@torch.no_grad()
def write(model: Model, t: Tokenizer, start: str, more: int = 40, warmth: float = 0.6, seed: int = 0) -> str:
    model.eval()
    g, x = torch.Generator().manual_seed(seed), torch.tensor([t.encode(start).ids])
    for _ in range(more):
        p = (model(x[:, -model.longest :])[0, -1] / warmth).softmax(0)
        x = torch.cat([x, torch.multinomial(p, 1, generator=g)[None]], 1)
    return " ".join(t.decode(x[0].tolist()).split())
```

| File | What is in it |
| --- | --- |
| [train.py](train.py) | A small language model trained from nothing on this computer. Its only book is the manual that comes with Python. |
| [demo.py](demo.py) | Follows a model that has never read a word, on its way through a manual with almost eighty thousand of them. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_train.py](test_train.py) | Tests of the training. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Looking only at the surprise in training | It also falls if the book is learned by heart. Keep a part secret. |
| Starting at full pace | The weights are still pure chance. Warm up first. |
| Never saving | After ten days of training, a power cut is a disaster |

## When to use it, and when not

- **Yes:** To understand it, and for special languages such as music or genes
- **No:** For an ordinary chat program: take a finished model, and train it further

## Try it yourself

1. There are 1,000 pieces, and all are equally likely. How large is the surprise?

   <details><summary>Answer</summary>

   ln(1,000) = 6.91.

   </details>

2. The book has about 181,000 pieces for training, and the model reads 717,000. How often does it read the book?

   <details><summary>Answer</summary>

   About four times.

   </details>

3. Why is the surprise at the secret part larger?

   <details><summary>Answer</summary>

   The model has read the other part several times, and knows some of it by heart.

   </details>

## Sources

- Radford and others, *Language Models are Unsupervised Multitask Learners*, 2019; Loshchilov and Hutter, *Decoupled Weight Decay Regularization*, 2019. The text is the language reference of Python.

---

Large language models. [All projects](../../index.md)
