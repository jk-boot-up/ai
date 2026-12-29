# Uncertain Reasoning

**The grass is wet in the morning. Did it rain, or was the sprinkler on? A look at the street helps.**

![one look, and it is nearly certain](docs/images/a-look-at-the-street.svg)

Logic says yes or no. Life mostly says "probably". In the 1980s, Judea Pearl found a tidy way to reason with things that are only probable: draw what causes what, write down a few numbers, and let the calculation go in every direction.

Such a net can go from causes to effects, but also back from effects to causes, as a doctor does. It even shows something very human: when one cause has been found, the others become less likely.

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
| **Bayesian network** | a drawing of causes and effects, with a small table of chances for each of them |
| **evidence** | what has been seen |
| **inference** | working out how likely the rest is, given what was seen |
| **explaining away** | one cause is found, and so another becomes less likely |
| **rejection sampling** | make up many days, and keep only those that fit what was seen |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to ask, n things | a net like a tree: O(n), with a cleverer method | O(2ⁿ) here | O(2ⁿ), and in general there is no quick way |
| Numbers needed | O(n) for few causes each | far fewer than 2ⁿ | 2ⁿ if everything depends on everything |
| Playing d days | O(d · n) | O(d · n) | what was seen is rare: almost all days are thrown away |

## The code

From [garden.py](garden.py):

```python
@dataclass(frozen=True)
class Node:
    """One thing that is true or false, its causes, and how likely it is for each combination of them."""

    name: str
    causes: tuple[str, ...]
    chance: dict[tuple[bool, ...], float]
```

```python
class Network:
    """The nodes stand in an order in which causes come before their effects."""

    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes

    def world(self, truth: dict[str, bool]) -> float:
        """How likely one complete world is: multiply along the network."""
        total = 1.0
        for node in self.nodes:
            p = node.chance[tuple(truth[c] for c in node.causes)]
            total *= p if truth[node.name] else 1 - p
        return total

    def ask(self, question: str, seen: dict[str, bool] | None = None) -> float:
        """How likely is it, now that we have seen this? Adds up all worlds that fit. O(2^nodes)."""
        fits = yes = 0.0
        for values in product([True, False], repeat=len(self.nodes)):
            truth = dict(zip((n.name for n in self.nodes), values, strict=True))
            if all(truth[name] == value for name, value in (seen or {}).items()):
                p = self.world(truth)
                fits += p
                yes += p * truth[question]
        if fits == 0:
            raise ValueError("what was seen is impossible in this network")
        return yes / fits

    def play(self, question: str, seen: dict[str, bool], days: int, rng: random.Random) -> tuple[float, int]:
        """The same answer by trying it out: make up days, and keep only those that fit what was seen."""
        kept = yes = 0
        for _ in range(days):
            truth: dict[str, bool] = {}
            for node in self.nodes:
                truth[node.name] = rng.random() < node.chance[tuple(truth[c] for c in node.causes)]
            if all(truth[name] == value for name, value in seen.items()):
                kept += 1
                yes += truth[question]
        return (yes / kept if kept else 0.0), kept
```

| File | What is in it |
| --- | --- |
| [garden.py](garden.py) | A small network of causes: rain, a sprinkler, wet grass. It answers questions about what cannot be seen. |
| [demo.py](demo.py) | Follows somebody who finds wet grass in the morning, and wonders whether it rained at night. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_garden.py](test_garden.py) | Tests of the network against sums by hand and against made-up nights. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Drawing the arrows from the effect to the cause | Arrows go from the cause to the effect. The calculation then works in both directions. |
| Believing that wet grass and wet street say the same thing | The street is wet only from rain. This difference is what makes it useful. |
| Leaving out a cause | If nobody thought of the neighbour with a hose, the net will never suspect him |

## When to use it, and when not

- **Yes:** Looking for the cause: medicine, machines, alarms
- **Yes:** Few examples, but good knowledge of how things are connected
- **No:** Pictures and texts, with thousands of values and no clear causes

## Try it yourself

1. The grass is dry. How likely is rain?

   <details><summary>Answer</summary>

   Ask `rain` with wet grass False: under 4%.

   </details>

2. Which single look outside tells you the most about rain?

   <details><summary>Answer</summary>

   The street. It hardly ever gets wet without rain.

   </details>

3. Add a neighbour who sometimes washes a car in the street. What changes?

   <details><summary>Answer</summary>

   Wet street gets one more cause, so it says less about rain.

   </details>

## Sources

- Pearl, *Probabilistic Reasoning in Intelligent Systems*, 1988. The sprinkler is his well-known example; the numbers here are made up.

---

Classic AI. [All projects](../../index.md)
