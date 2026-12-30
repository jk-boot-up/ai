# Deep Learning Framework

**Tables with many dimensions, written more or less exactly, on any chip. And building blocks for networks of any size.**

![one photo: three colours, four rows, five columns](docs/images/an-album-of-photos.svg)

A library for deep learning is really three things in one: a calculator for large tables, a memory that finds all slopes by itself, and a box of building blocks.

This project shows the parts that you need every day: shapes, shared memory, precision, your own blocks, and moving everything to the graphics chip. If there is none, everything still runs on the processor.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **tensor** | a table with any number of dimensions |
| **shape** | how many there are in each dimension |
| **view** | another look at the same numbers, without a copy |
| **broadcasting** | a small table is stretched until it fits the large one |
| **precision** | how many bits are used for each number |
| **device** | the chip on which a table lies |
| **module** | a building block that knows its weights |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Another shape for n numbers | O(1): nothing is copied | O(1) | O(n) if they do not lie side by side |
| Multiply two tables of n by n | O(n³), on thousands of small workers at once | O(n³) | O(n³) |
| Space for w weights | w bytes with 8 bits | 2 · w bytes with 16 bits | 4 · w bytes with 32 bits |

## The code

From [tensors.py](tensors.py):

```python
def best_device() -> torch.device:
    """The graphics chip if there is one: cuda from NVIDIA, mps in a Mac. Otherwise the processor."""
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("mps" if torch.backends.mps.is_available() else "cpu")
```

```python
class Block(nn.Module):
    """Our own building block: weigh, bend, weigh, and add what came in."""

    def __init__(self, width: int) -> None:
        super().__init__()
        self.inside = nn.Sequential(nn.Linear(width, 2 * width), nn.ReLU(), nn.Linear(2 * width, width))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.inside(x)
```

```python
class Network(nn.Module):
    """Blocks in a row. The library finds all the weights by itself, however deeply they are nested."""

    def __init__(self, inputs: int, width: int, blocks: int, answers: int) -> None:
        super().__init__()
        self.enter = nn.Linear(inputs, width)
        self.blocks = nn.ModuleList(Block(width) for _ in range(blocks))
        self.answer = nn.Linear(width, answers)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.enter(x)
        for block in self.blocks:
            x = block(x)
        return self.answer(x)
```

```python
def learn(device: torch.device, rounds: int = 100, seed: int = 0) -> list[float]:
    """The same training on any chip: only the network and the data have to be moved there."""
    torch.manual_seed(seed)
    x = torch.randn(256, 8)
    y = (x[:, 0] * x[:, 1] > 0).long()
    net = Network(8, 16, 2, 2).to(device)
    x, y = x.to(device), y.to(device)
    way = torch.optim.Adam(net.parameters(), 0.01)
    history = []
    for _ in range(rounds):
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x), y)
        loss.backward()
        way.step()
        history.append(loss.item())
    return history
```

| File | What is in it |
| --- | --- |
| [tensors.py](tensors.py) | What a deep learning library gives you: tables with any number of dimensions, on any chip, in any precision, and building blocks for networks. |
| [demo.py](demo.py) | Follows a photo album through the library: shapes, shared memory, precision, building blocks and the graphics chip. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_tensors.py](test_tensors.py) | Tests of the building blocks. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The network is on the graphics chip, and the data is not | Move both with `.to(device)` |
| Moving data back and forth in every step | The way there is slow. Calculate first, and then bring the result back once. |
| Changing a view and wondering why the original has changed | Use `clone()` if you want your own copy |
| Blocks in an ordinary list | Then the library does not find their weights. Use `nn.ModuleList`. |

## When to use it, and when not

- **Yes:** For every network from here on
- **No:** Tiny calculations on the graphics chip: getting there takes longer than the work

## Try it yourself

1. An album has the shape [2, 3, 4, 5]. What is the shape of the second colour of all photos?

   <details><summary>Answer</summary>

   [2, 4, 5]

   </details>

2. A model has seven billion weights. How much memory does it need with 16 bits?

   <details><summary>Answer</summary>

   14 GB. With 4 bits, it is 3.5 GB.

   </details>

3. How many weights are there in a block of width 16?

   <details><summary>Answer</summary>

   16·32 + 32 + 32·16 + 16 = 1,072.

   </details>

## Sources

- Paszke and others, *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, 2019.

---

Neural networks. [All projects](../../index.md)
