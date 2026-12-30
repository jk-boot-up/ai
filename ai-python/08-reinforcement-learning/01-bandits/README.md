# Bandits

**Three cafes in a new town. Always go to the one you like, or try something else? You have to do both.**

![you can only find out by going there](docs/images/new-in-town.svg)

Until now, somebody always knew the right answer. From here on, nobody does. You can only try things out, and see what happens.

The smallest form of this is choosing between a few cafes. It contains the most important question of the whole chapter: when should you use what you know, and when should you try something new?

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **reinforcement learning** | learning from what happens after your own actions |
| **reward** | what you get: here, a good visit |
| **exploration** | trying something new |
| **exploitation** | using what you know |
| **regret** | how much was missed, compared with always the best choice |
| **multi-armed bandit** | a gambling machine with several arms; that is where the name comes from |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one choice, k cafes | O(k) | O(k) | O(k) |
| Space | O(k) | O(k) | O(k) |
| Missed after n days | imaginative: O(log n) | curious: O(n), a small share each day | loyal: O(n), if it is stuck with the wrong one |

## The code

From [cafes.py](cafes.py):

```python
class Loyal(Guest):
    """Tries each cafe once, and then always goes where it was best so far."""

    def choose(self) -> int:
        return int(self.average().argmax())
```

```python
@dataclass
class Curious(Guest):
    """Epsilon-greedy: mostly the best one, but sometimes any other."""

    share: float = 0.1

    def choose(self) -> int:
        return int(self.rng.integers(self.cafes)) if self.rng.random() < self.share else int(self.average().argmax())
```

```python
class Hopeful(Guest):
    """UCB: gives every cafe the benefit of the doubt. The fewer visits, the larger the bonus."""

    def choose(self) -> int:
        bonus = np.sqrt(2 * math.log(self.visits.sum() + 1) / np.maximum(self.visits, 1))
        return int((self.average() + bonus).argmax())
```

```python
class Imaginative(Guest):
    """Thompson: imagines for each cafe how good it could be, given what was seen, and goes to the best one it has imagined."""

    def choose(self) -> int:
        return int(self.rng.beta(1 + self.good, 1 + self.visits - self.good).argmax())
```

```python
def year(kind: type[Guest], days: int, seed: int, chances: tuple[float, ...] = tuple(CAFES.values())) -> tuple[Guest, np.ndarray]:
    """Goes to a cafe every day. Returns the guest, and how much was missed after each day compared with always the best one."""
    rng = np.random.default_rng(seed)
    guest, missed = kind(len(chances), rng), np.empty(days)
    for d in range(days):
        c = guest.choose()
        guest.learn(c, float(rng.random() < chances[c]))
        missed[d] = max(chances) - chances[c]
    return guest, missed.cumsum()
```

| File | What is in it |
| --- | --- |
| [cafes.py](cafes.py) | Which of three cafes is best? Ways to choose between what you know and what you might be missing. |
| [demo.py](demo.py) | Follows four guests in a new town who look for the best of three cafes. |
| [test_cafes.py](test_cafes.py) | Tests of the guests. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Deciding for ever after one visit | A single bad day says almost nothing |
| Being equally curious for ever | Then something is missed every day, even after years |
| The cafes change over the years | Then old visits must count less |

## When to use it, and when not

- **Yes:** Choosing headlines, adverts, prices or medicines while you are still learning about them
- **No:** If today's choice changes what is possible tomorrow. Then you need the next projects.

## Try it yourself

1. A cafe was good 3 times out of 4. What does the imaginative guest think on average?

   <details><summary>Answer</summary>

   (3 + 1) / (4 + 2) = 67%.

   </details>

2. How much does the curious guest miss each day in the long run?

   <details><summary>Answer</summary>

   10% of the days at random, and each time about 0.13 on average: roughly 0.013.

   </details>

3. Why does a cafe that was never tried count as wonderful?

   <details><summary>Answer</summary>

   So that everybody tries it at least once.

   </details>

## Sources

- Robbins, 1952; Auer, Cesa-Bianchi and Fischer, 2002, for UCB; Thompson, 1933.

---

Learning by trying. [All projects](../../index.md)
