# Running an Open Model

**A language model on your own computer, without the internet, and nobody listens in. But will it fit? You can work that out before you download anything.**

> **Needs a bigger machine.** With 8 GB of memory, a model with 1 to 2 billion weights fits. For 8 billion, you need 16 GB, for 32 billion a graphics card with 24 GB, and for 70 billion about 64 GB. To really run one, you need a program such as Ollama, and 1 to 40 GB of free disk space.

![measure first, and then carry](docs/images/will-the-piano-fit-in-the-lift.svg)

Many language models are free to download. Then they run at home, even without the internet, and no question leaves your computer. But a model that is too large makes the computer crawl.

Here, you work out beforehand how much memory a model needs, how fast it can be at best, and which computer suits which model. The program only calculates. It downloads nothing, and starts no model.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **open weights** | the numbers of a model may be downloaded |
| **quantisation** | keeping each number with fewer digits, so that the file gets smaller |
| **context** | the conversation that the model has to keep in mind |
| **memory bandwidth** | how much can be read from memory in a second |
| **chat template** | the signs that show the model whose turn it is |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one word piece, w weights | O(w) | O(w) | O(w), much slower if a part is on the disk |
| Space for the weights | O(w) | O(w) | O(w) |
| Space for a conversation of n word pieces, l layers | O(n · l) | O(n · l) | O(n · l) |

These numbers are worked out, not measured. The speeds are upper limits: real programs stay below them. The sizes and computers are typical examples.

## The code

From [fits.py](fits.py):

```python
@dataclass(frozen=True)
class Model:
    """The build of a model. The numbers are typical of open models of this size."""

    name: str
    weights: float             # in billions
    layers: int
    memory_width: int = 1024   # how many numbers each layer remembers for a word, once for finding and once for passing on

    def file(self, bits: float) -> float:
        """Bytes of the file, if each weight is kept with so many bits."""
        return self.weights * 1e9 * bits / 8

    def talk(self, words: int) -> float:
        """Bytes for remembering a conversation: two rows for each layer and word piece, and two bytes for each number."""
        return 2 * self.layers * self.memory_width * 2 * words
```

```python
def file(self, bits: float) -> float:
    """Bytes of the file, if each weight is kept with so many bits."""
    return self.weights * 1e9 * bits / 8
```

```python
def talk(self, words: int) -> float:
    """Bytes for remembering a conversation: two rows for each layer and word piece, and two bytes for each number."""
    return 2 * self.layers * self.memory_width * 2 * words
```

```python
@dataclass(frozen=True)
class Computer:
    name: str
    memory: float              # in GB
    pace: float                # how many GB can be read from memory in a second
    busy: float                # GB that the system and other programs need
    disk: float = 2.0          # how many GB can be read from the disk in a second

    @property
    def free(self) -> float:
        return max(0.0, self.memory - self.busy)
```

```python
def needs(m: Model, bits: float = 4.5, words: int = 4000) -> float:
    """GB for the weights, the conversation, and a little extra for working."""
    return (m.file(bits) + m.talk(words)) / GB + 0.3
```

```python
def fits(m: Model, c: Computer, bits: float = 4.5, words: int = 4000) -> bool:
    return needs(m, bits, words) <= c.free
```

```python
def at_most(m: Model, c: Computer, bits: float = 4.5, words: int = 4000) -> float:
    """Word pieces a second, at the very best: for each one, all the weights have to be read once. What does not fit comes from the slow disk."""
    size, too_much = m.file(bits) / GB, max(0.0, needs(m, bits, words) - c.free)
    outside = min(size, too_much)
    return 1 / ((size - outside) / c.pace + outside / c.disk)
```

```python
def largest(c: Computer, **more) -> str:
    """The largest model that still fits."""
    return next((m.name for m in reversed(MODELS) if fits(m, c, **more)), "none")
```

```python
def as_text(talk: list[tuple[str, str]]) -> str:
    """A model only continues a text. So the conversation is written as one, with a sign for whose turn it is."""
    return "".join(f"<{who}>{what}</{who}>" for who, what in talk) + "<assistant>"
```

| File | What is in it |
| --- | --- |
| [fits.py](fits.py) | A real model on this computer: does it fit, how fast can it be, and how is it spoken to? |
| [demo.py](demo.py) | Follows the question whether a real language model would run on the computer at home. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_fits.py](test_fits.py) | Tests of the calculation. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the size of the file | The conversation and the other programs need memory as well |
| Taking the largest model that just about fits | As soon as you open a browser, everything slows down. Leave some room. |
| Using the wrong signs for the conversation | Each model has learned its own. With the wrong ones, it answers strangely. |

## When to use it, and when not

- **Yes:** When questions must stay private, when there is no internet, and for learning
- **No:** If you need the very best answers: the largest models do not fit at home

## Try it yourself

1. A model has 2 billion weights, with 4 bits each. How large is the file?

   <details><summary>Answer</summary>

   1 GB.

   </details>

2. The memory can read 100 GB a second, and the model has 5 GB. How many word pieces a second are possible at best?

   <details><summary>Answer</summary>

   20.

   </details>

3. Why does a long conversation need more and more memory?

   <details><summary>Answer</summary>

   The model keeps notes about every word piece, in each of its layers.

   </details>

## Sources

- Kwon and others, *Efficient Memory Management for Large Language Model Serving*, 2023; Dettmers and Zettlemoyer, *The Case for 4-bit Precision*, 2023.

---

Large language models. [All projects](../../index.md)
