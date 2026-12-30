# Running a Very Big Model

**Some models are so large that they do not fit on any single chip. How do you plan their home, and how do several chips share the work?**

> **Needs a bigger machine.** For the large model with 70 billion weights: 4 graphics chips with 80 GB each, 256 GB of ordinary memory and 200 GB of disk space. For the giant with 671 billion weights: 16 such chips. You can rent both by the hour.

![strips, or floors](docs/images/side-by-side-or-one-after-the-other.svg)

This project is about models that you cannot run on an ordinary computer. A large one needs 140 GB only for its weights, and even more if many people use it at the same time.

You still get to try everything out. The plan is calculated exactly, and the division of the work is rehearsed with small tables on pretended chips. At the end stands the command with which you would start it for real, and what you would need for that.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 220 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **tensor parallelism** | all chips work on the same word, each with a strip of every table |
| **pipeline parallelism** | each chip has some of the floors, and hands its result on |
| **key-value cache** | what the model has to remember of all texts so far |
| **memory bandwidth** | how quickly the weights can be fetched from memory |
| **continuous batching** | whoever is finished makes room at once for the next |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Memory, w weights, p people with n words | O(w) | O(w + p · n) | O(w + p · n): the notes become larger than the model |
| Time for a word, c chips | O(w / c) | O(w / c + sending) | O(w), if they mostly wait for each other |
| Places that are busy | all of them | about four out of five, if everybody moves up | a third, in fixed groups |

The demo runs on any computer. It only pretends to have several chips. The last command starts the real model, and works only on a computer with four large graphics chips and the vLLM library.

## The code

From [giant.py](giant.py):

```python
@dataclass
class Plan:
    """What stands in the description of a model."""

    name: str
    weights: float                                       # in billions
    floors: int
    heads: int                                           # heads for keys and values
    head: int                                            # numbers for each head
    working: float = 0                                   # billions of weights at work for a word (0: all)
```

```python
def for_weights(p: Plan, bits: int) -> float:
    """In gigabytes."""
    return p.weights * bits / 8
```

```python
def for_notes(p: Plan, words: int, people: int, bits: int = 16) -> float:
    """What it has to remember of the texts so far: two rows of numbers for each word on each floor (the key-value cache)."""
    return 2 * p.floors * p.heads * p.head * words * people * bits / 8 / 1e9
```

```python
def chips(p: Plan, bits: int, words: int, people: int, each: float = 80.0) -> int:
    """How many chips? A tenth of each stays free for calculating, and the number has to be a power of two, so that everything can be divided evenly."""
    n = ceil((for_weights(p, bits) + for_notes(p, words, people)) / (each * 0.9))
    return 1 if n <= 1 else 2 ** (n - 1).bit_length()
```

```python
def pace(p: Plan, bits: int, bandwidth: float, n: int = 1) -> float:
    """Words per second for one person. For each word, all working weights have to be fetched from memory once, and this is what takes so long.
    `bandwidth` in gigabytes per second for each chip."""
    return bandwidth * n / ((p.working or p.weights) * bits / 8)
```

```python
def side_by_side(x: torch.Tensor, up: torch.Tensor, down: torch.Tensor, cs: list[Chip]) -> torch.Tensor:
    """Tensor parallel: every table is cut into strips. All chips work on the same word at the same time, and at the end, they add up their parts."""
    for c, a, b in zip(cs, up.chunk(len(cs), 1), down.chunk(len(cs), 0), strict=True):
        c.tables = {"up": a, "down": b}
    parts = [torch.relu(x @ c.tables["up"]) @ c.tables["down"] for c in cs]
    total = torch.stack(parts).sum(0)
    for c in cs:
        c.get(total)
    return x + total
```

```python
def one_after_the_other(x: torch.Tensor, floors: list[tuple[torch.Tensor, torch.Tensor]], cs: list[Chip]) -> torch.Tensor:
    """Pipeline: every chip has some of the floors, and hands its result on to the next."""
    each = ceil(len(floors) / len(cs))
    for i, c in enumerate(cs):
        x = c.get(x)
        for up, down in floors[i * each : (i + 1) * each]:
            x = one_floor(x, up, down)
    return x
```

```python
def queue(lengths: list[int], places: int, at_once: bool) -> tuple[int, float]:
    """People ask questions, and the answers have different lengths. Either a group of them has to wait until the slowest has finished,
    or the next person moves up at once (continuous batching). Returns the steps, and which share of the places was busy."""
    waiting, inside, steps, busy = list(lengths), [], 0, 0
    while waiting or inside:
        if at_once or not inside:
            while waiting and len(inside) < places:
                inside.append(waiting.pop(0))
        steps += 1
        busy += len(inside)
        inside = [n - 1 for n in inside if n > 1]
    return steps, busy / (steps * places)
```

```python
def command(p: Plan, n: int, words: int, model: str) -> str:
    """How to start it with vLLM on a computer with n chips."""
    return f"vllm serve {model} --tensor-parallel-size {n} --max-model-len {words}"
```

| File | What is in it |
| --- | --- |
| [giant.py](giant.py) | A model that fills several graphics chips: plans what is needed, and rehearses with small tables how the work is divided. |
| [demo.py](demo.py) | Plans the move of a giant into its new home, and rehearses it on a small computer. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_giant.py](test_giant.py) | Tests of the plan and of the rehearsal. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Planning only for the weights | With many people and long texts, the notes need more room than the model |
| Chips with a slow connection | Side by side, they have to exchange something on every floor |
| Buying before renting | Rent such a computer for an hour first, and measure |

## When to use it, and when not

- **Yes:** If the data may not leave the house, or if very many people use it
- **No:** If a small model is good enough, or if only a few questions come in: then a paid service is cheaper

## Try it yourself

1. A model has 30 billion weights with 8 bits each. How much memory is that?

   <details><summary>Answer</summary>

   30 GB.

   </details>

2. The memory delivers 100 GB per second, and the weights take up 20 GB. How many words a second are possible?

   <details><summary>Answer</summary>

   At most 5.

   </details>

3. Why is the giant with experts quicker than one would expect?

   <details><summary>Answer</summary>

   For each word, only 37 of its 671 billion weights have to be fetched.

   </details>

## Sources

- Shoeybi and others, *Megatron-LM*, 2019; Kwon and others, *Efficient Memory Management for Large Language Model Serving with PagedAttention*, 2023.

---

Large language models. [All projects](../../index.md)
