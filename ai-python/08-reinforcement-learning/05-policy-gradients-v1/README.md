# Policy Gradients

**Do not ask how good each action is. Learn the habit directly: more of what went well, and less of what went badly.**

![the direction that says: more of it](docs/images/make-it-more-likely.svg)

So far, we have learned how good everything is, and then chosen the best. You can also skip that, and learn the behaviour itself.

It works like training a dog: whatever went well is repeated more often. It is a rough method, but it is honest, and it is also behind the training of today's language models.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **policy** | the habit: how likely is each action in each situation |
| **policy gradient** | in which direction the weights must go so that a good action becomes more likely |
| **return** | everything that still came after an action |
| **baseline** | what is compared with: better than what? |
| **REINFORCE** | the name of this simple method |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n pushes, w weights | O(n · w) | O(n · w) | O(n · w) |
| Space | O(n) | O(n): whole games are kept | O(n) |
| Games needed | hundreds | thousands | very many: each game says little |

## The code

From [habit.py](habit.py):

```python
class Habit:
    """Only four weights. They say how likely it is to push to the right."""

    def __init__(self, seed: int = 0) -> None:
        self.w, self.rng = np.zeros(4), np.random.default_rng(seed)

    def chance(self, s: np.ndarray) -> np.ndarray:
        return 1 / (1 + np.exp(-np.clip(features(s) @ self.w, -30, 30)))

    def choose(self, s: np.ndarray) -> np.ndarray:
        """Throws a dice with this chance. So it tries things out by itself."""
        return self.rng.random(len(s)) < self.chance(s)

    def more_of_it(self, s: np.ndarray, right: np.ndarray) -> np.ndarray:
        """In which direction do the weights have to go so that exactly this push becomes more likely?"""
        return (right - self.chance(s))[:, None] * features(s)
```

```python
def games(habit: Habit, many: int, seed: int, longest: int = 200) -> tuple[list[np.ndarray], list[np.ndarray]]:
    """Plays many games to the end. Returns the states and the pushes of each game."""
    world, S, A, end = Poles(many, seed, longest), [], [], np.full(many, longest)
    for t in range(longest):
        s, a = world.s, habit.choose(world.s)
        _, _, over = world.act(a)
        S.append(s)
        A.append(a)
        end = np.where(over & (end == longest), t + 1, end)
        if (end <= t + 1).all():
            break
    S, A = np.array(S), np.array(A)
    return [S[: end[i], i] for i in range(many)], [A[: end[i], i] for i in range(many)]
```

```python
def still_to_come(length: int, patience: float) -> np.ndarray:
    """For each push: how many points came afterwards? Later ones count a little less."""
    out, total = np.empty(length), 0.0
    for t in range(length - 1, -1, -1):
        total = 1 + patience * total
        out[t] = total
    return out
```

```python
def learn(habit: Habit, rounds: int = 40, many: int = 20, rate: float = 10.0, patience: float = 0.98, compare: bool = True, seed: int = 0) -> list[float]:
    """After each round of games, every push is made more or less likely. With `compare`, only what was better than average counts as good."""
    history = []
    for i in range(rounds):
        S, A = games(habit, many, seed * 1000 + i)
        came = [still_to_come(len(s), patience) for s in S]
        good = np.concatenate(came)
        if compare:
            good = (good - good.mean()) / (good.std() + 1e-8)
        else:
            good = good / 20
        habit.w += rate * (good[:, None] * habit.more_of_it(np.concatenate(S), np.concatenate(A))).mean(axis=0)
        history.append(float(np.mean([len(s) for s in S])))
    return history
```

| File | What is in it |
| --- | --- |
| [habit.py](habit.py) | Learning the habit directly, by hand: do more of what went well, and less of what went badly. |
| [demo.py](demo.py) | Follows a habit with only four weights that learns to balance a pole. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_habit.py](test_habit.py) | Tests of the habit. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Giving credit to a push for what came before it | Count only what came afterwards |
| Everything counts as good, because points are never below zero | Compare with the average |
| Using old games again | They belong to an older habit. Play new ones, or be very careful. |

## When to use it, and when not

- **Yes:** If chance belongs to it, or if there are very many actions
- **No:** If every try is expensive: it needs a lot of them

## Try it yourself

1. A game had 3 steps, one point each, and patience 0.5. What still came at the first step?

   <details><summary>Answer</summary>

   1 + 0.5 + 0.25 = 1.75.

   </details>

2. The chance for right was 90%, and it pushed right. Does the habit change much?

   <details><summary>Answer</summary>

   No, only by 10% of the inputs. What it does anyway needs little learning.

   </details>

3. What happens if all games are equally long?

   <details><summary>Answer</summary>

   Compared with the average, there is still early and late. Without that, nothing could be learned.

   </details>

## Sources

- Williams, *Simple Statistical Gradient-following Algorithms for Connectionist Reinforcement Learning*, 1992.

## The same, written in another way

- [05-policy-gradients-v2](../05-policy-gradients-v2): with the usual library

---

Learning by trying. [All projects](../../index.md)
