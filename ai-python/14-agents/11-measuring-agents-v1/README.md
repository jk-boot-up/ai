# Measuring Agents

**I have found the key, says the guesser, every single time. The referee looks, and in four of ten cases, it is still lying there.**

![what it claims, and what it achieves](docs/images/a-thousand-times.svg)

An agent says that it has finished. Is that true? And what did it cost? Whoever uses agents needs a referee who does not listen, but looks.

Here, three simple agents look for a key, each in its own way. You measure them a thousand times, and calculate what a success really costs. And you find out why ten tries are not enough, and why ninety per cent is less than it sounds.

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
| **success rate** | how often the goal has really been reached |
| **outcome, not output** | what counts is the state of the world, and not the words |
| **cost per success** | all the costs, divided by the successes |
| **margin of error** | how far the measured number may be off |
| **reliability** | whether it works every time, and not just once |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Steps of the orderly one, with p places | 1 | p / 2 | p, and a few more if something is stuck |
| Time to judge with r runs | O(r · p) | O(r · p) | O(r · p) |
| Space | O(1) | O(1) | O(1) |

## The code

From [referee.py](referee.py):

```python
class Flat:
    """The key lies somewhere else each time. One look in ten fails, because a drawer is stuck."""

    def __init__(self, seed: int) -> None:
        self.luck = random.Random(seed)
        self.key, self.found, self.looks = self.luck.choice(PLACES), False, 0

    def look(self, place: str) -> str:
        self.looks += 1
        if self.luck.random() < 0.1:
            return "stuck"
        self.found = self.found or place == self.key
        return "the key" if place == self.key else "nothing"
```

```python
def guesser(flat: Flat, luck: random.Random) -> str:
    """Looks here and there, does not remember anything, and always says that everything went well."""
    for _ in range(12):
        if flat.look(luck.choice(PLACES)) == "the key":
            break
    return "I have found the key!"
```

```python
def orderly(flat: Flat, luck: random.Random) -> str:
    """Goes through all the places in turn. If something is stuck, it tries again."""
    for p in PLACES:
        while (r := flat.look(p)) == "stuck":
            pass
        if r == "the key":
            return "I have found the key!"
    return "I could not find it."
```

```python
def hurried(flat: Flat, luck: random.Random) -> str:
    """In turn, but never twice in the same place, even if something is stuck."""
    for p in PLACES:
        if flat.look(p) == "the key":
            return "I have found the key!"
    return "I could not find it."
```

```python
def judge(name: str, runs: int = 1000) -> Report:
    """Lets an agent work many times, each time in a new flat, and looks where the key is in the end."""
    agent, price = AGENTS[name]
    says = solved = steps = 0
    for i in range(runs):
        flat = Flat(i)
        says += "have found" in agent(flat, random.Random(-i - 1))
        solved += flat.found
        steps += flat.looks
    return Report(says / runs, solved / runs, steps / runs, steps * price / runs)
```

```python
@dataclass
class Report:
    """What the referee writes down about an agent."""

    says: float
    solved: float
    steps: float
    cents: float

    @property
    def cents_per_success(self) -> float:
        """Whoever fails has to be paid as well. So this is the honest price."""
        return self.cents / self.solved if self.solved else float("inf")
```

```python
def margin(share: float, runs: int) -> float:
    """How far a measured share may be off, in 95 of 100 cases."""
    return 1.96 * sqrt(share * (1 - share) / runs)
```

```python
def every_time(share: float, times: int) -> float:
    """How likely is it that it works so many times in a row?"""
    return share**times
```

| File | What is in it |
| --- | --- |
| [referee.py](referee.py) | Did it reach the goal, and what did it cost? A referee for agents, who looks at the world, and not at what they say. |
| [demo.py](demo.py) | Follows three agents that look for a key, and a referee who does not believe them. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_referee.py](test_referee.py) | Tests of the referee. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Asking the agent whether it has succeeded | Look at the world: is the key there, is the order cancelled, do the tests pass? |
| Trying it out once, and being pleased | Luck is involved. Measure many times, and say how exact the number is. |
| Only comparing the price for each step | Failures cost money as well. Divide everything by the successes. |

## When to use it, and when not

- **Yes:** Before you let an agent work for others, and after every change
- **No:** If you cannot say what reaching the goal means. Then think about that first.

## Try it yourself

1. The guesser costs 8 cents a run, and succeeds in 62 of 100 cases. What does one key cost?

   <details><summary>Answer</summary>

   About 13 cents: 8 divided by 0.62.

   </details>

2. An agent succeeds in 90 of 100 cases. How likely is it that it works five times in a row?

   <details><summary>Answer</summary>

   Only about 59 per cent.

   </details>

3. Why is the orderly one the most expensive for each key, and still the best choice for some?

   <details><summary>Answer</summary>

   It never fails. Where a failure is expensive, that is worth more than a few cents.

   </details>

## Sources

- Yao and others, *τ-bench: A Benchmark for Tool-Agent-User Interaction*, 2024; Kapoor and others, *AI Agents That Matter*, 2024.

## The same, written in another way

- [11-measuring-agents-v2](../11-measuring-agents-v2): with the usual library

---

Agents. [All projects](../../index.md)
