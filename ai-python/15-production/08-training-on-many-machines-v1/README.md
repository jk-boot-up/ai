# Training on Many Machines

**The large models learn on thousands of machines at the same time. How do you share such work, so that in the end, everybody has the same result?**

> **Needs a bigger machine.** For the real thing, you need several graphics chips with a fast connection. Two of them are enough to try it out. The very large models learn on thousands, for weeks.

![in the circle, nobody is overloaded](docs/images/the-boss-or-a-ring.svg)

One machine would need centuries for a large model. So the work is shared: everybody takes some of the examples, or everybody takes a part of the model. And in between, they have to talk to each other all the time.

Here, you play that through on one computer, with four workers, and count every number that travels between them. The result is exactly the same as if one had done it alone.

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
| **data parallelism** | everybody has the whole model, but different examples |
| **pipeline parallelism** | everybody has a few layers, as on an assembly line |
| **all-reduce** | everybody ends up with the sum of all the parts |
| **ring** | each one only talks to the neighbour |
| **gradient** | in which direction the weights should change |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Numbers over the busiest desk, w weights, n workers | O(w), in a ring | O(w) | O(n · w), through a boss |
| Work for each with m examples | O(m · w / n) | O(m · w / n) | O(m · w / n) |
| Space for each | O(w / n), if the layers are shared | O(w) | O(w) |

The four workers live in one program here and take turns, so nothing gets faster. What is real are the results and the counted numbers. The seconds at the end are worked out: one second of work, a billion weights, and a line for ten billion numbers a second.

## The code

From [team.py](team.py):

```python
def alone(w: list[np.ndarray], x: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
    """One machine does everything."""
    s = forward(w, x)
    return backward(w, s, (s[-1] - y) / len(x))
```

```python
class Wire:
    """Counts what travels between the workers."""

    def __init__(self) -> None:
        self.numbers, self.busiest = 0, {}

    def send(self, who: int, much: np.ndarray) -> np.ndarray:
        self.numbers += much.size
        self.busiest[who] = self.busiest.get(who, 0) + much.size
        return much.copy()
```

```python
def through_a_boss(parts: list[np.ndarray], wire: Wire) -> list[np.ndarray]:
    """Everybody sends everything to the first one, who adds it up, and sends it back to everybody."""
    total = parts[0] + sum(wire.send(0, p) for p in parts[1:])
    return [total] + [wire.send(0, total) for _ in parts[1:]]
```

```python
def in_a_ring(parts: list[np.ndarray], wire: Wire) -> list[np.ndarray]:
    """Everybody sits in a circle, and only ever passes one piece on to the neighbour. First the pieces are added up, and then handed round."""
    n = len(parts)
    pieces = [np.array_split(p.ravel().copy(), n) for p in parts]
    for t in range(n - 1):
        moving = [(i, (i - t) % n, wire.send(i, pieces[i][(i - t) % n])) for i in range(n)]
        for i, k, p in moving:
            pieces[(i + 1) % n][k] += p
    for t in range(n - 1):
        moving = [(i, (i + 1 - t) % n, wire.send(i, pieces[i][(i + 1 - t) % n])) for i in range(n)]
        for i, k, p in moving:
            pieces[(i + 1) % n][k] = p
    return [np.concatenate(p).reshape(parts[0].shape) for p in pieces]
```

```python
def share_the_examples(w: list[np.ndarray], x: np.ndarray, y: np.ndarray, workers: int, way=in_a_ring) -> tuple[list[np.ndarray], Wire]:
    """Everybody has the whole model, but only a part of the examples. In the end, all of them get the same average."""
    wire = Wire()
    each = [alone(w, a, b) for a, b in zip(np.array_split(x, workers), np.array_split(y, workers), strict=True)]
    done = [way([g[i] for g in each], wire) for i in range(len(w))]
    assert all(np.allclose(d[0], other) for d in done for other in d)              # nobody has a different result
    return [d[0] / workers for d in done], wire
```

```python
def share_the_layers(w: list[np.ndarray], x: np.ndarray, y: np.ndarray) -> tuple[list[np.ndarray], Wire]:
    """Each worker has only one layer, as on an assembly line. What travels is not the weights, but the half-finished work."""
    wire, s = Wire(), [x]
    for i, m in enumerate(w):
        z = s[-1] @ m
        s.append(np.maximum(0, z) if i < len(w) - 1 else z)
        if i < len(w) - 1:
            wire.send(i, s[-1])
    off, grads = (s[-1] - y) / len(x), [None] * len(w)
    for i in reversed(range(len(w))):
        grads[i] = s[i].T @ off
        if i:
            off = wire.send(i, (off @ w[i].T) * (s[i] > 0))
    return grads, wire
```

```python
def seconds(workers: int, work: float = 1.0, weights: float = 1e9, line: float = 10e9) -> float:
    """How long one step takes: the work gets shorter with every worker, and the ring hardly does. `line` is how many numbers it carries in a second."""
    return work / workers + 2 * weights * (workers - 1) / workers / line
```

| File | What is in it |
| --- | --- |
| [team.py](team.py) | How work is shared among many machines, shown on one computer: four workers, and every number that travels between them is counted. |
| [demo.py](demo.py) | Follows one training step that four workers do together. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_team.py](test_team.py) | Tests of the team. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting to divide by the number of workers | Then everybody takes steps that are much too large |
| Giving all of them the same examples | Then they all do the same work, and nothing is won |
| Adding machines when the line is the problem | They then wait for each other even longer |

## When to use it, and when not

- **Yes:** If the training takes days, or if the model does not fit into one machine
- **No:** As long as one machine is enough. That is simpler, and nothing has to travel.

## Try it yourself

1. 512 examples are shared among 4 workers. How many does each one get?

   <details><summary>Answer</summary>

   128.

   </details>

2. In a ring of 4, each one passes on a quarter at a time. How many times?

   <details><summary>Answer</summary>

   Six: three times for adding up, and three times for handing round.

   </details>

3. Why are 64 workers not 64 times as fast?

   <details><summary>Answer</summary>

   The work gets smaller, but the talking does not.

   </details>

## Sources

- Rabenseifner, *Optimization of Collective Reduction Operations*, 2004; Huang and others, *GPipe*, 2018; Rajbhandari and others, *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*, 2020.

## The same, written in another way

- 08-training-on-many-machines-v2: with the usual library, not written yet

---

Running AI for real. [All projects](../../index.md)
