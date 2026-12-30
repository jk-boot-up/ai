# Quantisation with PyTorch

**A small writer has to get by with less and less memory. With four bits, nobody notices. With two, it only stammers. Unless it practises.**

> **Needs a bigger machine.** A model with 70 billion weights needs 35 GB even with 4 bits. A computer with 48 GB or more can run it, slowly.

![it gets used to the thick gloves](docs/images/practise-on-the-ladder.svg)

A language model writes word after word. A small mistake at the beginning can spoil the whole story. Does it still survive the rounding?

You make a small transformer coarser and coarser, and read what it writes. And you see how a little practice helps, even with only three rungs for each weight.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 45 seconds and about 590 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **group quantisation** | every 32 weights get a ladder of their own |
| **post-training quantisation** | rounding a finished model |
| **quantisation-aware training** | practising while the weights are already rounded |
| **straight-through estimator** | rounding on the way there, and pretending on the way back that nothing happened |
| **perplexity** | a measure of surprise |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Memory, w weights, b bits, groups of g | O(w · b) | O(w · (b + 16 / g)) | O(w · b + 16 · w), if every weight had its own ladder |
| Time for one word | O(w), with less to fetch | O(w) | O(w) |
| Quality with 4 bits | nobody notices | a tiny bit worse | poor, with single very large weights |

## The code

From [small.py](small.py):

```python
def ladder(w: torch.Tensor, bits: int, group: int = 32) -> tuple[torch.Tensor, torch.Tensor]:
    """Rounds the weights in groups of 32. Each group has its own distance between the rungs. The number of columns must be divisible by the group."""
    top = 2 ** (bits - 1) - 1
    g = w.view(w.shape[0], -1, group)
    step = g.abs().amax(2, keepdim=True).clamp_min(1e-8) / top
    return (g / step).round().clamp(-top, top).to(torch.int8), step
```

```python
class Coarse(nn.Module):
    """A linear layer that only keeps the rungs. With 4 bits, two of them share a byte."""

    def __init__(self, old: nn.Linear, bits: int, group: int = 32) -> None:
        super().__init__()
        q, step = ladder(old.weight.data, bits, group)
        self.bits, self.form = bits, q.shape
        if bits <= 4:
            flat = (q.flatten() + 8).to(torch.uint8)
            q = flat[::2] << 4 | flat[1::2]
        self.register_buffer("rungs", q)
        self.register_buffer("step", step.half())
        self.bias = old.bias

    def weight(self) -> torch.Tensor:
        q = torch.stack([self.rungs >> 4, self.rungs & 15], 1).flatten().to(torch.int8) - 8 if self.bits <= 4 else self.rungs
        return (q.view(self.form) * self.step.float()).flatten(1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return nn.functional.linear(x, self.weight(), self.bias)
```

```python
def shrink(net: Writer, bits: int, group: int = 32) -> Writer:
    """A copy, in which all linear layers in the blocks stand on the ladder."""
    net = copy.deepcopy(net)
    for block in net.blocks:
        block.qkv, block.mix = Coarse(block.qkv, bits, group), Coarse(block.mix, bits, group)
        block.think[0], block.think[2] = Coarse(block.think[0], bits, group), Coarse(block.think[2], bits, group)
    return net
```

```python
def room(net: Writer) -> int:
    """The bytes for the blocks."""
    return sum(t.numel() * t.element_size() for t in [*net.blocks.parameters(), *net.blocks.buffers()])
```

```python
@torch.no_grad()
def surprise(net: Writer, texts: list[str]) -> float:
    total = count = 0
    for t in texts:
        x = torch.tensor([[NUMBER[w] for w in t.split()]])
        total += nn.functional.cross_entropy(net(x[:, :-1])[0], x[0, 1:], reduction="sum").item()
        count += x.shape[1] - 1
    return total / count
```

```python
@torch.no_grad()
def good(net: Writer, many: int = 200, seed: int = 0) -> float:
    """The share of stories without a mistake."""
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[tale(r).split()[0]]] for _ in range(many)])
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(net(x)[:, -1].softmax(1), 1, generator=g)], 1)
    return sum(not mistakes(" ".join(WORDS[i] for i in row).split(" <end>")[0]) for row in x.tolist()) / many
```

```python
class Rounded(torch.autograd.Function):
    """Rounds on the way there, and pretends on the way back that nothing has been rounded."""

    @staticmethod
    def forward(ctx, w: torch.Tensor, bits: int, group: int) -> torch.Tensor:
        q, step = ladder(w, bits, group)
        return (q * step).view_as(w)

    @staticmethod
    def backward(ctx, g: torch.Tensor) -> tuple[torch.Tensor, None, None]:
        return g, None, None
```

```python
def practise(net: Writer, texts: list[str], bits: int, steps: int = 150) -> Writer:
    """Trains a little more, while the weights are already rounded. So the model gets used to the ladder."""
    net = copy.deepcopy(net)
    layers = [m for b in net.blocks for m in (b.qkv, b.mix, b.think[0], b.think[2])]
    for m in layers:
        m.__class__, m.bits = Practising, bits
    learn(net, texts, steps, rate=0.001)
    for m in layers:
        m.__class__ = nn.Linear
    return net
```

| File | What is in it |
| --- | --- |
| [small.py](small.py) | A language model with 8, 4 and fewer bits, with PyTorch: every small group of weights gets a ladder of its own. |
| [demo.py](demo.py) | Follows a small writer that has to get by with less and less memory. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_small.py](test_small.py) | Tests of the ladder for language models. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Rounding all tables | The word tables and the small norms are better left exact: they take up little room |
| Measuring only the surprise | It hardly rises with 3 bits, but the stories already get worse. Read them, too. |
| Practising without passing the slopes on | Rounding has no slope. You have to pretend. |

## When to use it, and when not

- **Yes:** Almost always, when a finished language model is to run on a small computer
- **No:** Fewer than four bits, unless the model has practised for it

## Try it yourself

1. A group has 32 weights with 4 bits, and a step with 16 bits. How many bits is that for each weight?

   <details><summary>Answer</summary>

   4 + 16 / 32 = 4.5.

   </details>

2. Which model with 4 bits still fits into a computer with 8 GB?

   <details><summary>Answer</summary>

   One with about 8 billion weights: 4 GB.

   </details>

3. Why are small groups more exact?

   <details><summary>Answer</summary>

   A single large weight then only spoils its few neighbours.

   </details>

## Sources

- Dettmers and others, *LLM.int8()*, 2022; Frantar and others, *GPTQ*, 2022; Bengio, Léonard and Courville, *Estimating or Propagating Gradients Through Stochastic Neurons*, 2013.

## The same, written in another way

- [15-quantisation-v1](../15-quantisation-v1): by hand

---

Large language models. [All projects](../../index.md)
