# Training Loop with PyTorch

**Five lines for each handful, and a power cut in the middle. The training goes on as if nothing had happened.**

![five lines for each handful](docs/images/five-lines.svg)

With PyTorch, the loop is five lines long. Around it are the things that you need in daily life: somebody who deals the cards, a place to store everything, and a table of the mistakes.

Large trainings run for weeks, and something always breaks. So you learn to stop, to store, and to go on exactly where you were.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 10 seconds and about 320 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **DataLoader** | mixes the examples and deals them in handfuls |
| **module** | a network, or a part of one, that knows its weights |
| **checkpoint** | everything that is needed to go on later |
| **state dict** | all weights with their names |
| **confusion matrix** | how often each digit was read as which |
| **`train()` and `eval()`** | the switch between learning and exam |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n examples, w weights | O(n · w) | O(n · w) | O(n · w) |
| Size of a stored training | O(w) | O(w): the optimiser needs twice as much as the weights | O(w) |
| Work lost in a power cut | nothing | half the time since the last store | all, if nothing was stored |

## The code

From [training.py](training.py):

```python
class Reader(nn.Module):
    """A network that reads digits: 64 points in, ten marks out."""

    def __init__(self, hidden: int = 64) -> None:
        super().__init__()
        self.body = nn.Sequential(nn.Linear(64, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU())
        self.answer = nn.Linear(hidden, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.answer(self.body(x))
```

```python
@dataclass
class Trainer:
    """Everything that belongs to a training, so that it can be stored and continued."""

    net: nn.Module
    rate: float = 0.003
    round: int = 0
    history: list[float] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.way = torch.optim.AdamW(self.net.parameters(), self.rate)

    def one_round(self, data: DataLoader) -> float:
        """The heart of every training: five lines for each handful."""
        self.net.train()
        total = 0.0
        for x, y in data:
            self.way.zero_grad()
            loss = nn.functional.cross_entropy(self.net(x), y)
            loss.backward()
            self.way.step()
            total += loss.item() * len(y)
        self.round += 1
        self.history.append(total / len(data.dataset))
        return self.history[-1]

    def store(self) -> bytes:
        """The weights are not enough: the optimiser has a memory, too."""
        box = io.BytesIO()
        torch.save({"net": self.net.state_dict(), "way": self.way.state_dict(), "round": self.round, "history": self.history}, box)
        return box.getvalue()

    def load(self, stored: bytes) -> None:
        saved = torch.load(io.BytesIO(stored), weights_only=True)
        self.net.load_state_dict(saved["net"])
        self.way.load_state_dict(saved["way"])
        self.round, self.history = saved["round"], saved["history"]
```

```python
@torch.no_grad()
def examine(net: nn.Module, data: DataLoader) -> tuple[float, float, torch.Tensor]:
    """The surprise, the share of right answers, and a table: how often each digit was read as which."""
    net.eval()
    x, y = next(iter(data))
    marks = net(x)
    table = torch.zeros(10, 10, dtype=torch.long)
    table.index_put_((y, marks.argmax(1)), torch.ones_like(y), accumulate=True)
    return nn.functional.cross_entropy(marks, y).item(), (marks.argmax(1) == y).float().mean().item(), table
```

```python
def loaders(batch: int = 32, seed: int = 0) -> tuple[DataLoader, DataLoader, DataLoader]:
    """Digits for learning (mixed anew in each round), for watching, and for the exam."""
    X, y = load_digits(return_X_y=True)
    data = TensorDataset(torch.tensor(X / 16, dtype=torch.float32), torch.tensor(y))
    learn, watch, exam = random_split(data, [1197, 300, 300], torch.Generator().manual_seed(seed))
    return DataLoader(learn, batch, shuffle=True, generator=torch.Generator().manual_seed(seed)), DataLoader(watch, 300), DataLoader(exam, 300)
```

| File | What is in it |
| --- | --- |
| [training.py](training.py) | The training loop with PyTorch: loaders, a loop that you can stop and continue, and a picture of the mistakes. |
| [demo.py](demo.py) | Follows a training that is interrupted by a power cut, and goes on as if nothing had happened. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_training.py](test_training.py) | Tests of the loop, and of stopping and going on. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| `zero_grad()` is forgotten | Old slopes pile up. It still learns a little, and that makes it hard to find. |
| Only the weights are stored | Store the optimiser as well, or it begins again without its memory |
| Loading a file from strangers | Use `weights_only=True`. Otherwise a file can run any program on your machine. |

## When to use it, and when not

- **Yes:** For every training in this course from now on
- **No:** Storing after every single step: that takes longer than learning

## Try it yourself

1. Which five lines belong together?

   <details><summary>Answer</summary>

   Clear, forwards with the loss, back, step, and the note about the loss.

   </details>

2. Why is a stored training three times larger than its weights?

   <details><summary>Answer</summary>

   The optimiser remembers two more numbers for each weight.

   </details>

3. The surprise while learning is higher than on the watched digits in the first round. Why?

   <details><summary>Answer</summary>

   It is the average over the whole round, and at its beginning the network knew nothing.

   </details>

## Sources

- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [07-training-loop-v1](../07-training-loop-v1): by hand

---

Neural networks. [All projects](../../index.md)
