# Deep Q-Network

**Balance a pole on a cart. No situation ever comes twice, so a network takes the place of the table.**

![left or right, fifty times a second](docs/images/balance-a-broomstick.svg)

Balance a broomstick on your hand: it never stands exactly as it did before. A table with one row for each situation is useless here.

So a network guesses the numbers. But it only learns in a stable way with two tricks: a memory from which it practises, and a calm copy of itself. In this form, computers learned dozens of old video games.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 11 seconds and about 320 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **deep Q-network** | a network that says how good each action is |
| **replay buffer** | the memory from which it practises |
| **target network** | the calm copy, which follows slowly |
| **episode** | one game, from the start to the fall |
| **continuous state** | exact numbers, not a list of situations |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one lesson, handful b, w weights | O(b · w) | O(b · w) | O(b · w) |
| Space | O(w + memory) | O(w + memory) | O(w + memory) |
| Learning | a few thousand pushes | it goes up and down | it falls apart, without the two tricks |

## The code

From [pole.py](pole.py):

```python
class Poles:
    """Many carts at once, each with a pole that must not fall. Four numbers: place, speed, angle, speed of the angle."""

    def __init__(self, many: int = 1, seed: int = 0, longest: int = 200) -> None:
        self.rng, self.many, self.longest = np.random.default_rng(seed), many, longest
        self.s, self.age = self.fresh(many), np.zeros(many, int)

    def fresh(self, n: int) -> np.ndarray:
        return self.rng.uniform(-0.05, 0.05, (n, 4))

    def act(self, right: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Pushes each cart to the left or right for a fiftieth of a second. Returns the new state, which poles fell, and which are over.
        Carts that are over begin anew by themselves, and `self.s` is then their new start."""
        x, v, a, w = self.s.T
        push = np.where(right, 10.0, -10.0)
        t = (push + 0.05 * w**2 * np.sin(a)) / 1.1
        turn = (9.8 * np.sin(a) - np.cos(a) * t) / (0.5 * (4 / 3 - 0.1 * np.cos(a) ** 2 / 1.1))
        faster = t - 0.05 * turn * np.cos(a) / 1.1
        after = np.stack([x + 0.02 * v, v + 0.02 * faster, a + 0.02 * w, w + 0.02 * turn], 1)
        self.age += 1
        fell = (np.abs(after[:, 0]) > 2.4) | (np.abs(after[:, 2]) > 0.2095)
        over = fell | (self.age >= self.longest)
        self.s = np.where(over[:, None], self.fresh(self.many), after)
        self.age = np.where(over, 0, self.age)
        return after, fell, over
```

```python
class Memory:
    """The last few thousand experiences. The oldest ones are overwritten."""

    def __init__(self, room: int = 20_000) -> None:
        self.s, self.new = np.zeros((room, 4), np.float32), np.zeros((room, 4), np.float32)
        self.a, self.fell, self.room, self.n = np.zeros(room, np.int64), np.zeros(room, np.float32), room, 0

    def add(self, s: np.ndarray, a: np.ndarray, new: np.ndarray, fell: np.ndarray) -> None:
        i = np.arange(self.n, self.n + len(a)) % self.room
        self.s[i], self.a[i], self.new[i], self.fell[i] = s, a, new, fell
        self.n += len(a)

    def draw(self, k: int, rng: np.random.Generator) -> list[torch.Tensor]:
        i = rng.integers(0, min(self.n, self.room), k)
        return [torch.from_numpy(t[i]) for t in (self.s, self.a, self.new, self.fell)]
```

```python
class Player:
    def __init__(self, seed: int = 0, memory: bool = True, calm: bool = True, rate: float = 0.001) -> None:
        self.net, self.rng = network(seed), np.random.default_rng(seed)
        self.goal = copy.deepcopy(self.net)
        self.memory = Memory(20_000 if memory else 16)
        self.calm, self.way = calm, torch.optim.Adam(self.net.parameters(), rate)

    @torch.no_grad()
    def choose(self, s: np.ndarray, curious: float = 0.0) -> np.ndarray:
        best = self.net(torch.tensor(s, dtype=torch.float32) / SCALE).argmax(1).numpy()
        return np.where(self.rng.random(len(s)) < curious, self.rng.integers(0, 2, len(s)), best)

    def practise(self, k: int = 128, patience: float = 0.99) -> None:
        """What should the number have been? One point for standing, plus the best hope afterwards. After a fall, there is no hope."""
        s, a, new, fell = self.memory.draw(k, self.rng)
        with torch.no_grad():
            hope = (self.goal if self.calm else self.net)(new / SCALE).max(1).values
            should = 1 + patience * hope * (1 - fell)
        said = self.net(s / SCALE)[torch.arange(k), a]
        self.way.zero_grad()
        nn.functional.smooth_l1_loss(said, should).backward()
        nn.utils.clip_grad_norm_(self.net.parameters(), 10.0)
        self.way.step()
        with torch.no_grad():                       # the calm copy follows slowly
            for g, p in zip(self.goal.parameters(), self.net.parameters(), strict=True):
                g += 0.01 * (p - g)
```

```python
def school(player: Player, steps: int = 3000, seed: int = 0, watch: int = 1000) -> list[float]:
    """Sixteen poles at once. Curious at first, and then less and less. Returns the exam marks along the way."""
    world, marks = Poles(16, seed), []
    for i in range(steps):
        curious = max(0.05, 1 - i / (steps * 0.3))
        s = world.s
        a = player.choose(s, curious)
        new, fell, _ = world.act(a)
        player.memory.add(s, a, new, fell)
        if i > 30:
            player.practise()
        if (i + 1) % watch == 0:
            marks.append(exam(player.choose))
    return marks
```

```python
def exam(choose, poles: int = 50, seed: int = 99) -> float:
    """How many steps does the pole stand on average, at most 200?"""
    world, total, open_ = Poles(poles, seed), np.zeros(poles), np.ones(poles, bool)
    for _ in range(200):
        _, _, over = world.act(choose(world.s))
        total += open_
        open_ &= ~over
    return float(total.mean())
```

| File | What is in it |
| --- | --- |
| [pole.py](pole.py) | Balancing a pole with a deep Q-network: a network in place of the table, a memory to practise from, and a calm copy as a goal. |
| [demo.py](demo.py) | Follows a cart that learns to balance a pole, only by letting it fall many times. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pole.py](test_pole.py) | Tests of the world, the memory and the player. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The time is over, and it counts as a fall | Then it believes that standing for long is bad. Only a real fall ends all hope. |
| Learning only from the last few steps | They are all alike, and it forgets the rest. Draw from the memory at random. |
| The goal moves with every step | Use a calm copy for the goal |

## When to use it, and when not

- **Yes:** A few possible actions, and situations made of numbers or pictures
- **No:** Actions that are numbers themselves, such as how far to turn the wheel

## Try it yourself

1. The pole stands, and the calm copy hopes for 20. What should the number be, with patience 0.99?

   <details><summary>Answer</summary>

   1 + 0.99 · 20 = 20.8.

   </details>

2. And if the pole has fallen?

   <details><summary>Answer</summary>

   Only 1: after that, nothing more comes.

   </details>

3. Why is a pole that moves fast to the right hard to save?

   <details><summary>Answer</summary>

   The cart has to get under it, and there is not enough time.

   </details>

## Sources

- Mnih and others, *Human-level Control through Deep Reinforcement Learning*, 2015; Barto, Sutton and Anderson, 1983, for the pole on the cart.

---

Learning by trying. [All projects](../../index.md)
