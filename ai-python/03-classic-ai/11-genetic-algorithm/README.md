# Genetic Algorithm

**Twenty things, one rucksack. Let sixty random packings have children, and wait for the good ones.**

![the best rucksack of each generation](docs/images/generation-after-generation.svg)

Nature has never made a plan, and still there are eagles. It makes many different ones, the better ones have more children, and children differ a little from their parents. A genetic algorithm does the same with solutions of a problem.

It needs to know nothing about the problem except how good a solution is. That makes it useful for messy tasks, and it is also why it should not be the first thing that you try.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **population** | all solutions of one generation |
| **fitness** | how good a solution is |
| **selection** | better ones become parents more often |
| **crossover** | a child takes each part from one of its two parents |
| **mutation** | a small change by chance |
| **elitism** | the best ones live on unchanged, so that nothing good is lost |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time | O(generations · size · things) | the same | the same |
| Space | O(size · things) | O(size · things) | O(size · things) |
| Quality | the best packing | within 1 or 2 percent of it | everybody becomes alike too early, and nothing new appears |

For this small rucksack, an exact method finds the best packing at once. It is in the code as `exact`, to check the result.

## The code

From [rucksack.py](rucksack.py):

```python
def value(packing: Packing, things: list[Thing], limit: int) -> int:
    """The value of all packed things. If they are too heavy, the packing is worth nothing or less."""
    weight = sum(t.weight for t, packed in zip(things, packing, strict=True) if packed)
    if weight > limit:
        return limit - weight
    return sum(t.value for t, packed in zip(things, packing, strict=True) if packed)
```

```python
def child(mother: Packing, father: Packing, rng: random.Random, change: float) -> Packing:
    """Each thing is taken from the mother or from the father, and now and then one is flipped by chance."""
    return tuple((m if rng.random() < 0.5 else f) != (rng.random() < change) for m, f in zip(mother, father, strict=True))
```

```python
def parent(people: list[Packing], worth: dict[Packing, int], rng: random.Random, rivals: int = 3) -> Packing:
    """A small contest: three are drawn by chance, and the best of them becomes a parent."""
    return max(rng.sample(people, rivals), key=worth.get)
```

```python
def evolve(things: list[Thing], limit: int, generations: int, size: int, rng: random.Random, change: float = 0.05) -> list[Packing]:
    """Returns the best packing of each generation. O(generations * size * things)."""
    people = [tuple(rng.random() < 0.3 for _ in things) for _ in range(size)]
    best = []
    for _ in range(generations):
        worth = {p: value(p, things, limit) for p in people}
        ranked = sorted(people, key=lambda p: -worth[p])
        best.append(ranked[0])
        people = ranked[:2] + [child(parent(people, worth, rng), parent(people, worth, rng), rng, change) for _ in range(size - 2)]
    return best
```

| File | What is in it |
| --- | --- |
| [rucksack.py](rucksack.py) | Packing a rucksack by evolution: many packings, the better ones have children, and children differ a little. |
| [demo.py](demo.py) | Follows a hiker who lets a rucksack pack itself, generation after generation. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_rucksack.py](test_rucksack.py) | Tests of the value, the children and the evolution. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| No small changes | After some generations all packings are alike, and children cannot be better than their parents |
| Too many changes | Then it is only guessing: good packings are destroyed at once |
| Throwing away everything that is too heavy | Give it a bad value that says how much too heavy it is, so that evolution can find its way back |

## When to use it, and when not

- **Yes:** Tasks where you can measure how good a solution is, but not how to improve it
- **Yes:** Shapes, designs and settings
- **No:** Smooth tasks with a slope: gradient descent is thousands of times faster
- **No:** Small tasks with an exact method

## Try it yourself

1. Why does the best value never fall?

   <details><summary>Answer</summary>

   The two best packings are copied into the next generation without a change.

   </details>

2. The hiker insists on the guitar. What do you change?

   <details><summary>Answer</summary>

   Give the guitar a very high value, or put it in first and let the rest evolve with a limit of 72.

   </details>

3. What happens if all 60 packings of the first generation are too heavy?

   <details><summary>Answer</summary>

   They all have values below zero. The least heavy ones win, and after some generations they fit.

   </details>

## Sources

- Holland, *Adaptation in Natural and Artificial Systems*, 1975.

---

Classic AI. [All projects](../../index.md)
