# Actor-Critic

**A player acts, and a coach says at once whether it was better or worse than expected. Both learn from each other.**

![the coach notices it at once](docs/images/better-than-expected.svg)

Waiting for the end of the game to find out whether a push was good takes long, and there is much luck in it. A coach on the edge of the field helps: they say at every moment what they expect.

This pair is the most successful method in this chapter. In its careful form, called PPO, it trains robots and also language models.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 19 seconds and about 330 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **actor** | the player: the habit |
| **critic** | the coach: how much is still to come from here |
| **advantage** | how much better it was than expected |
| **GAE** | adds later surprises, a little weaker each time |
| **PPO** | uses games several times, but never moves the habit too far in one go |
| **clipping** | the limit for how far it may move |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n pushes, k times | O(n · k) | O(n · k) | O(n · k) |
| Space | O(n) | O(n) | O(n) |
| Learning | after a few rounds | steady | with too large steps, it collapses |

## The code

From [coach.py](coach.py):

```python
class Team(nn.Module):
    """The player says how likely each push is. The coach says how many points are still to come from here."""

    def __init__(self, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.player = nn.Sequential(nn.Linear(4, 64), nn.Tanh(), nn.Linear(64, 2))
        self.coach = nn.Sequential(nn.Linear(4, 64), nn.Tanh(), nn.Linear(64, 1))

    def forward(self, s: torch.Tensor) -> tuple[torch.distributions.Categorical, torch.Tensor]:
        s = s / SCALE
        return torch.distributions.Categorical(logits=self.player(s)), self.coach(s)[..., 0]
```

```python
def better_than_expected(said: torch.Tensor, last: torch.Tensor, fell: torch.Tensor, over: torch.Tensor, hope: torch.Tensor,
                         patience: float = 0.98, trust: float = 0.95) -> torch.Tensor:
    """For each step: what came (one point and the new hope) minus what the coach had expected. Later surprises are added, a little weaker each.
    `said`: what the coach said before each step; `hope`: what it says about the state right after it."""
    out, total = torch.zeros_like(said), torch.zeros_like(last)
    for t in range(len(said) - 1, -1, -1):
        surprise = 1 + patience * hope[t] * (1 - fell[t]) - said[t]
        total = surprise + patience * trust * (1 - over[t]) * total
        out[t] = total
    return out
```

```python
def play(team: Team, world: Poles, steps: int) -> dict[str, torch.Tensor]:
    kept: dict[str, list] = {k: [] for k in ("s", "a", "log", "said", "hope", "fell", "over")}
    for _ in range(steps):
        s = torch.tensor(world.s, dtype=torch.float32)
        with torch.no_grad():
            choice, said = team(s)
            a = choice.sample()
            new, fell, over = world.act(a.numpy())
            hope = team(torch.tensor(new, dtype=torch.float32))[1]
        for k, v in zip(kept, (s, a, choice.log_prob(a), said, hope, torch.tensor(fell).float(), torch.tensor(over).float()), strict=True):
            kept[k].append(v)
    return {k: torch.stack(v) for k, v in kept.items()}
```

```python
def learn(team: Team, rounds: int = 30, many: int = 16, steps: int = 64, rate: float = 0.005, again: int = 4, limit: float = 0.2, seed: int = 0) -> list[float]:
    """PPO: uses each handful of games several times, but never moves the habit too far in one go."""
    world, way, marks = Poles(many, seed), torch.optim.Adam(team.parameters(), rate), []
    for _ in range(rounds):
        k = play(team, world, steps)
        gain = better_than_expected(k["said"], k["said"][-1], k["fell"], k["over"], k["hope"])
        goal, good = (gain + k["said"]).flatten(), ((gain - gain.mean()) / (gain.std() + 1e-6)).flatten()
        s, a, old = k["s"].flatten(0, 1), k["a"].flatten(), k["log"].flatten()
        for _ in range(again):
            for part in torch.randperm(len(a)).split(256):
                choice, said = team(s[part])
                ratio = (choice.log_prob(a[part]) - old[part]).exp()
                careful = torch.minimum(ratio * good[part], ratio.clamp(1 - limit, 1 + limit) * good[part]).mean()
                way.zero_grad()
                (-careful + 0.005 * nn.functional.smooth_l1_loss(said, goal[part]) * 100 - 0.005 * choice.entropy().mean()).backward()
                nn.utils.clip_grad_norm_(team.parameters(), 0.5)
                way.step()
        marks.append(exam(team))
    return marks
```

| File | What is in it |
| --- | --- |
| [coach.py](coach.py) | A player and a coach: one acts, and the other says at once whether it was better or worse than expected. |
| [demo.py](demo.py) | Follows a player who balances a pole, and a coach who comments on every single push. |
| [test_coach.py](test_coach.py) | Tests of the coach and the team. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The time is over, and the coach thinks the pole has fallen | Ask the coach about the last state, and only set it to zero after a real fall |
| Surprises run over into the next game | Cut them off at the end of each game |
| Too many steps with the same games | Then the habit has moved away from what it has seen. Set a limit. |

## When to use it, and when not

- **Yes:** As the first choice for games, robots, and everything else that can be tried out often
- **No:** If you cannot simulate it, and each try costs money

## Try it yourself

1. The coach expected 10. One point came, and now they expect 3. How big is the surprise?

   <details><summary>Answer</summary>

   1 + 3 - 10 = -6.

   </details>

2. Why does a mistake reach back to earlier pushes?

   <details><summary>Answer</summary>

   They may have led to it. So later surprises are added, a little weaker each time.

   </details>

3. When is the coach useless?

   <details><summary>Answer</summary>

   In situations that they have hardly ever seen.

   </details>

## Sources

- Barto, Sutton and Anderson, 1983; Schulman and others, *High-Dimensional Continuous Control Using Generalized Advantage Estimation*, 2016, and *Proximal Policy Optimization Algorithms*, 2017.

---

Learning by trying. [All projects](../../index.md)
