# Policy Gradients with PyTorch

**A boat drifts on a river. It must find the landing stage and stay there, and it must not become too sure too early.**

![only at the stage is there any pay](docs/images/a-boat-on-the-river.svg)

With the library, a habit can be a whole network, and there may be as many actions as you like. The slopes come for free.

A new difficulty appears here: the pay comes late, and most of the time there is none at all. A habit that settles too early finds nothing. So we pay a small bonus for being undecided.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 10 seconds and about 310 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **categorical distribution** | a dice with uneven sides, one for each action |
| **log probability** | what is made larger if an action was good |
| **entropy bonus** | a little pay for being undecided |
| **sparse reward** | most of the time, there is no pay at all |
| **vectorised world** | many boats at the same time |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n steps, w weights | O(n · w) | O(n · w) | O(n · w) |
| Space | O(n) | O(n) | O(n) |
| With pay that comes rarely | found by luck | many rounds | never found |

## The code

From [habit.py](habit.py):

```python
class Boat:
    """Another world: a boat on a river, 11 places wide. The current drifts it, and it must reach the landing stage in the middle and stay.
    Three actions: left, stay, right. Points come only on the stage, so most of the time nothing at all is paid."""

    def __init__(self, many: int, seed: int = 0) -> None:
        self.rng, self.many = np.random.default_rng(seed), many

    def play(self, net: nn.Module, steps: int = 20) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        x = self.rng.integers(0, 11, self.many)
        S, A, R = [], [], []
        for _ in range(steps):
            s = torch.nn.functional.one_hot(torch.tensor(x), 11).float()
            with torch.no_grad():
                a = torch.distributions.Categorical(logits=net(s)).sample()
            x = np.clip(x + a.numpy() - 1 + (self.rng.random(self.many) < 0.2), 0, 10)
            S.append(s)
            A.append(a)
            R.append(torch.tensor(x == 5).float())
        return torch.stack(S), torch.stack(A), torch.stack(R)
```

```python
def network(inputs: int, actions: int, seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(inputs, 32), nn.Tanh(), nn.Linear(32, actions))
```

```python
def still_to_come(pay: torch.Tensor, patience: float) -> torch.Tensor:
    """What came after each step. The first dimension is time."""
    out, total = torch.zeros_like(pay), torch.zeros_like(pay[0])
    for t in range(len(pay) - 1, -1, -1):
        total = pay[t] + patience * total
        out[t] = total
    return out
```

```python
def step(net: nn.Module, way: torch.optim.Optimizer, s: torch.Tensor, a: torch.Tensor, good: torch.Tensor, curious: float) -> float:
    """Makes good actions more likely. The bonus keeps the habit from becoming too sure too early. Returns how undecided it is."""
    choice = torch.distributions.Categorical(logits=net(s))
    undecided = choice.entropy().mean()
    way.zero_grad()
    (-(choice.log_prob(a) * good).mean() - curious * undecided).backward()
    way.step()
    return undecided.item()
```

```python
def learn_boat(curious: float = 0.01, rounds: int = 60, rate: float = 0.02, seed: int = 0) -> tuple[nn.Module, list[float], list[float]]:
    """Compares each step with the average of all boats at the same time."""
    net, world = network(11, 3, seed), Boat(32, seed)
    way, earned, doubt = torch.optim.Adam(net.parameters(), rate), [], []
    for _ in range(rounds):
        s, a, pay = world.play(net)
        came = still_to_come(pay, 0.9)
        good = came - came.mean(dim=1, keepdim=True)
        doubt.append(step(net, way, s.flatten(0, 1), a.flatten(), good.flatten() / (good.std() + 1e-6), curious))
        earned.append(pay.sum(0).mean().item())
    return net, earned, doubt
```

```python
def learn_pole(rounds: int = 30, many: int = 16, rate: float = 0.02, seed: int = 0) -> list[float]:
    """The pole again, now with a network."""
    net, history = network(4, 2, seed), []
    way, scale = torch.optim.Adam(net.parameters(), rate), torch.tensor([2.4, 3.0, 0.21, 3.0])
    for i in range(rounds):
        world, S, A, alive = Poles(many, seed * 1000 + i), [], [], []
        on = np.ones(many, bool)
        while on.any():
            s = torch.tensor(world.s, dtype=torch.float32) / scale
            with torch.no_grad():
                a = torch.distributions.Categorical(logits=net(s)).sample()
            S.append(s)
            A.append(a)
            alive.append(torch.tensor(on))
            _, _, over = world.act(a.numpy())
            on &= ~over
        s, a, on_ = torch.stack(S), torch.stack(A), torch.stack(alive)
        came = still_to_come(on_.float(), 0.98)[on_]
        step(net, way, s[on_], a[on_], (came - came.mean()) / (came.std() + 1e-6), 0.0)
        history.append(on_.sum(0).float().mean().item())
    return history
```

| File | What is in it |
| --- | --- |
| [habit.py](habit.py) | Learning the habit directly, with PyTorch: a small network, a choice of three pushes, and a bonus for staying curious. |
| [demo.py](demo.py) | Follows a boat on a river that learns to find the landing stage, and to stay curious for long enough. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_habit.py](test_habit.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting the minus sign | The library goes downhill, but we want more. So we make the negative smaller. |
| A bonus that is too large | Then the boat stays undecided for ever, and drifts |
| Slopes through the choice itself | Choose without a memory, and calculate the chances again when learning |

## When to use it, and when not

- **Yes:** Several actions, chance, and many worlds at the same time
- **No:** If one round is very expensive. Then an old experience should be used more than once.

## Try it yourself

1. The boat gets 0, 0, 0, 1, 1, with patience 0.9. What still came at the fourth step?

   <details><summary>Answer</summary>

   1 + 0.9 = 1.90.

   </details>

2. How undecided is a boat with three equally likely actions?

   <details><summary>Answer</summary>

   ln(3) = 1.10, which is the largest possible value.

   </details>

3. Why does the boat steer left in place 6?

   <details><summary>Answer</summary>

   The stage is in place 5, and the current pushes it to the right.

   </details>

## Sources

- Williams, 1992; Mnih and others, *Asynchronous Methods for Deep Reinforcement Learning*, 2016, for the bonus.

## The same, written in another way

- [05-policy-gradients-v1](../05-policy-gradients-v1): by hand

---

Learning by trying. [All projects](../../index.md)
