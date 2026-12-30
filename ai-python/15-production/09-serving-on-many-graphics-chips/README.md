# Serving on Many Graphics Chips

**The model does not fit into any computer in the world. And there are a thousand people waiting. How do the big companies do it?**

> **Needs a bigger machine.** For the big model itself, you would need at least eight graphics chips for data centres with 80 GB each, connected very quickly, and about six kilowatts for one group. Programs such as vLLM or SGLang do the sharing. You can rent such machines by the hour.

![a slice of every layer for each chip](docs/images/share-every-table.svg)

The largest language models have hundreds of billions of weights. No single graphics chip can hold one of them. So eight of them join forces, and twenty such groups stand side by side.

This cannot be tried out at home. But you can calculate it, and you can try out the most important trick with a small table: sharing a layer among several chips without changing the result. Here, you find out what it takes for a thousand visitors, and why it matters to which desk you are sent.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **tensor parallelism** | every table is shared among several chips |
| **replica** | a complete copy of the model |
| **key-value cache** | what the model remembers about a conversation |
| **bandwidth** | how fast a chip can read its own memory |
| **prefix-aware routing** | sending somebody to the desk that already knows the beginning |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Chips for a model of size S, with room R each | 1 | S / R | S / R, rounded up to a power of two |
| Space for v conversations of n words | O(v · n) | O(v · n) | O(v · n) |
| Words to read for a known beginning of n words | O(1), at the right desk | O(1) | O(n), at a strange desk |

This is a calculation with round numbers, and not a measurement. The big model needs about 400 gigabytes of fast memory, and one group of eight chips costs as much as a house. A computer with 8 GB of memory can only run models that are about two hundred times smaller.

## The code

From [hall.py](hall.py):

```python
@dataclass
class Model:
    """A very big model, described by a few numbers."""

    name: str
    weights: float  # how many numbers it has
    bytes_each: float  # how much room each of them takes
    layers: int
    width_kv: int  # numbers that are remembered for each word, in each layer

    @property
    def size(self) -> float:
        return self.weights * self.bytes_each

    def memory(self, words: int) -> float:
        """What has to be remembered for one conversation: for each word, in each layer, two rows of numbers with two bytes each."""
        return words * self.layers * 2 * self.width_kv * 2
```

```python
def memory(self, words: int) -> float:
    """What has to be remembered for one conversation: for each word, in each layer, two rows of numbers with two bytes each."""
    return words * self.layers * 2 * self.width_kv * 2
```

```python
@dataclass
class Chip:
    name: str
    room: float  # bytes
    reads: float  # bytes a second from its own memory
    watts: float
```

```python
def fits(m: Model, c: Chip, spare: float = 0.1) -> bool:
    return m.size < c.room * (1 - spare)
```

```python
def chips_for_one_copy(m: Model, c: Chip, spare: float = 0.3) -> int:
    """How many chips have to stand together so that the model fits at all? Usually a power of two. Some room is kept free for conversations."""
    n = 1
    while m.size > n * c.room * (1 - spare):
        n *= 2
    return n
```

```python
def visitors_for_one_copy(m: Model, c: Chip, chips: int, words: int) -> int:
    """How many conversations fit into the room that is left?"""
    return int((chips * c.room * 0.95 - m.size) / m.memory(words))
```

```python
def copies(m: Model, c: Chip, visitors: int, words: int) -> tuple[int, int]:
    """How many copies of the model, and how many chips in all?"""
    n = chips_for_one_copy(m, c)
    k = ceil(visitors / visitors_for_one_copy(m, c, n, words))
    return k, k * n
```

```python
def words_a_second(m: Model, c: Chip, chips: int) -> float:
    """At most, for one visitor: for each word, all the weights have to be read once."""
    return chips * c.reads / m.size
```

```python
def split(w: np.ndarray, x: np.ndarray, chips: int) -> tuple[np.ndarray, list[int]]:
    """One layer, shared among several chips: each has a few rows of the table, calculates its part, and then they put the parts together."""
    parts = np.array_split(w, chips)
    return np.concatenate([p @ x for p in parts]), [p.size for p in parts]
```

```python
def desks(questions: list[str], n: int, clever: bool) -> int:
    """Hands the visitors out to several copies. Whoever has the beginning of a conversation in memory does not have to read it again.
    Returns how many words have to be read."""
    known: list[set[str]] = [set() for _ in range(n)]
    read = 0
    for i, q in enumerate(questions):
        start, rest = q.split("|")
        d = next((k for k in range(n) if start in known[k]), i % n) if clever else i % n
        read += len(rest.split()) + (0 if start in known[d] else len(start.split()))
        known[d].add(start)
    return read
```

| File | What is in it |
| --- | --- |
| [hall.py](hall.py) | A thousand visitors and one very big model: how a model is shared among many graphics chips, and what that takes. |
| [demo.py](demo.py) | Follows a very big model that fits into no single chip, and a thousand people who want to talk to it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_hall.py](test_hall.py) | Tests of the big hall. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only counting the weights | The conversations need room as well. With long ones, there is only space for a few dozen people. |
| Sending visitors to any desk | Then the whole beginning has to be read again. Here, that was six times as much work. |
| Thinking that twice as many chips are always twice as fast | They have to talk to each other after each layer. That is not in this simple calculation. |

## When to use it, and when not

- **Yes:** If a model is too large for one chip, or if there are more visitors than one group can carry
- **No:** If a smaller model is good enough. It costs a hundredth, and runs on a single chip, or even at home.

## Try it yourself

1. One copy carries 52 conversations. How many copies are needed for 300 visitors?

   <details><summary>Answer</summary>

   Six.

   </details>

2. Why does a copy need eight chips, if five would have enough room for the weights?

   <details><summary>Answer</summary>

   Some room has to be left for the conversations, and tables are easy to divide by eight.

   </details>

3. With conversations of 2,000 words, 40 chips are enough in place of 160. Why?

   <details><summary>Answer</summary>

   Each conversation takes only a quarter of the room, so four times as many fit in.

   </details>

## Sources

- Shoeybi and others, *Megatron-LM*, 2019; Kwon and others, *Efficient Memory Management for Large Language Model Serving with PagedAttention*, 2023; Pope and others, *Efficiently Scaling Transformer Inference*, 2022.

---

Running AI for real. [All projects](../../index.md)
