# Q-Learning

**A taxi driver without a map. After a thousand rides, they know the town, although nobody ever explained it.**

![move the number towards the surprise](docs/images/a-little-surprise.svg)

In the last project, the robot knew all the rules. The taxi driver does not. They do not know where the walls are, or that one has to pick up a guest first.

They only notice what happens: a cost, a complaint, or a happy guest. From that, they fill a table with one number for each situation and each action. That is enough.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **Q-value** | how good an action is in a situation |
| **model-free** | without knowing the rules of the world |
| **temporal difference** | the surprise: what I now believe, minus what I believed before |
| **learning rate** | how much a new experience counts |
| **off-policy** | it learns the best way, even while it is trying out other ones |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one lesson, a actions | O(a) | O(a) | O(a) |
| Space, s situations | O(s · a) | O(s · a) | O(s · a): too large for real towns |
| Lessons needed | O(s · a) with luck | many times that | never finished, if some situations are never visited |

## The code

From [taxi.py](taxi.py):

```python
class Town:
    """Where the taxi is, where the guest waits (4 = in the taxi), and where the guest wants to go."""

    situations = 25 * 5 * 4

    def __init__(self, seed: int = 0) -> None:
        self.rng, self.places = np.random.default_rng(seed), list(PLACES.values())

    def new(self) -> int:
        self.r, self.c = map(int, self.rng.integers(0, 5, 2))
        self.guest, self.goal = map(int, self.rng.choice(4, 2, replace=False))
        return self.number()

    def number(self) -> int:
        return ((self.r * 5 + self.c) * 5 + self.guest) * 4 + self.goal

    def act(self, a: int) -> tuple[int, float, bool]:
        """Every step costs 1, a mistake with the guest 10, and arriving brings 20."""
        pay, done, here = -1.0, False, (self.r, self.c)
        if a < 4:
            to = (self.r + (a == 1) - (a == 0), self.c + (a == 2) - (a == 3))
            if 0 <= to[0] < 5 and 0 <= to[1] < 5 and (here, to) not in WALLS and (to, here) not in WALLS:
                self.r, self.c = to
        elif a == 4 and self.guest < 4 and here == self.places[self.guest]:
            self.guest = 4
        elif a == 5 and self.guest == 4 and here == self.places[self.goal]:
            pay, done = 20.0, True
        else:
            pay = -10.0
        return self.number(), pay, done
```

```python
class Driver:
    """Learns how good each action is in each situation: a bit of the old number, and a bit of what has just been seen."""

    def __init__(self, seed: int = 0, step: float = 0.5, patience: float = 0.95) -> None:
        self.q = np.zeros((Town.situations, len(ACTIONS)))
        self.rng, self.step, self.patience = np.random.default_rng(seed), step, patience

    def choose(self, s: int, curious: float = 0.0) -> int:
        return int(self.rng.integers(6)) if self.rng.random() < curious else int(self.q[s].argmax())

    def learn(self, s: int, a: int, pay: float, new: int, done: bool) -> float:
        """What it got, plus the best it can hope for from there. Returns how surprised it was."""
        hope = pay + (0 if done else self.patience * self.q[new].max())
        surprise = hope - self.q[s, a]
        self.q[s, a] += self.step * surprise
        return surprise
```

```python
def drive(town: Town, driver: Driver, curious: float = 0.0, learning: bool = False, longest: int = 200) -> tuple[float, int]:
    """One ride. Returns what was earned, and the number of steps."""
    s, earned = town.new(), 0.0
    for i in range(longest):
        a = driver.choose(s, curious)
        new, pay, done = town.act(a)
        if learning:
            driver.learn(s, a, pay, new, done)
        earned, s = earned + pay, new
        if done:
            return earned, i + 1
    return earned, longest
```

```python
def school(rides: int, seed: int = 0, curious: float = 0.1) -> tuple[Driver, list[float]]:
    town, driver = Town(seed), Driver(seed)
    return driver, [drive(town, driver, curious, True)[0] for _ in range(rides)]
```

```python
def exam(driver: Driver, rides: int = 300, seed: int = 99) -> tuple[float, float]:
    """Without curiosity and without learning: the average earning, and the average number of steps."""
    town = Town(seed)
    done = [drive(town, driver) for _ in range(rides)]
    return float(np.mean([e for e, _ in done])), float(np.mean([n for _, n in done]))
```

| File | What is in it |
| --- | --- |
| [taxi.py](taxi.py) | A taxi that learns its town only by driving: a table with one number for each situation and each action. |
| [demo.py](demo.py) | Follows a taxi driver without a map who learns a town by driving around in it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_taxi.py](test_taxi.py) | Tests of the town and the driver. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| No curiosity | Then it only knows the first way that it has found |
| Curiosity in the exam | There, it should show what it knows |
| Rewarding the wrong thing | If picking up a guest paid something, it would pick up and set down for ever |

## When to use it, and when not

- **Yes:** Small worlds with a few thousand situations
- **No:** Pictures or exact numbers: no situation ever comes twice

## Try it yourself

1. Why are there 500 situations?

   <details><summary>Answer</summary>

   25 squares, 5 places for the guest (4 stops and the taxi), 4 destinations: 25 · 5 · 4.

   </details>

2. The old number is 0, the step 0.5, the pay -10, and nothing better is known. What is the new number?

   <details><summary>Answer</summary>

   0 + 0.5 · (-10 - 0) = -5.

   </details>

3. Why is there a cost for every step?

   <details><summary>Answer</summary>

   Otherwise it would not matter how long the ride takes.

   </details>

## Sources

- Watkins, *Learning from Delayed Rewards*, 1989; Dietterich, 2000, for the taxi.

---

Learning by trying. [All projects](../../index.md)
