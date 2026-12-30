# Graph Network with PyTorch

**Six hundred pupils, and only the real friendships are written down. Then the network suggests new friends.**

![walk through the list once](docs/images/listening-with-a-list.svg)

In a large school, most pupils do not know each other. A full table of everybody with everybody would be almost empty, so we store only the friendships that exist.

Then we try whether some friends should count more than others, and let the network guess who could become friends. That is how the suggestions in social networks work.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 12 seconds and about 300 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **edge list** | two rows: who, and with whom |
| **sparse** | almost everything is empty, and only the rest is stored |
| **attention** | how much somebody counts is learned |
| **link prediction** | guessing connections that are missing |
| **negative sampling** | random strangers as examples of no |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one layer, n people, e friendships | O(n + e) | O(n + e) | O(n²) if everybody knows everybody |
| Space | O(n + e) | O(n + e) | O(n²) |
| Points for one pair | O(1) | O(1) | O(n²) for all pairs |

## The code

From [friends.py](friends.py):

```python
def both_ways(pairs: torch.Tensor, n: int) -> torch.Tensor:
    """Every friendship in both directions, and everybody with themselves."""
    self_ = torch.arange(n).expand(2, n)
    return torch.cat([pairs, pairs.flip(0), self_], dim=1)
```

```python
class Average(nn.Module):
    """Everybody takes the average of what the friends say. Works on the list of friendships, never on a full table."""

    def __init__(self, inputs: int, outputs: int) -> None:
        super().__init__()
        self.weigh = nn.Linear(inputs, outputs)

    def forward(self, x: torch.Tensor, edges: torch.Tensor) -> torch.Tensor:
        to, from_ = edges
        x = self.weigh(x)
        total = torch.zeros_like(x).index_add_(0, to, x[from_])
        return total / torch.bincount(to, minlength=len(x))[:, None]
```

```python
class Attention(nn.Module):
    """Not every friend counts the same: how much, is learned from both of them."""

    def __init__(self, inputs: int, outputs: int) -> None:
        super().__init__()
        self.weigh = nn.Linear(inputs, outputs)
        self.score = nn.Linear(2 * outputs, 1)

    def shares(self, x: torch.Tensor, edges: torch.Tensor) -> torch.Tensor:
        """For each person, shares over the friends that add up to 1."""
        to, from_ = edges
        s = nn.functional.leaky_relu(self.score(torch.cat([x[to], x[from_]], 1))[:, 0], 0.2)
        s = (s - s.max()).exp()
        return s / torch.zeros(len(x)).index_add_(0, to, s)[to]

    def forward(self, x: torch.Tensor, edges: torch.Tensor) -> torch.Tensor:
        x = self.weigh(x)
        return torch.zeros_like(x).index_add_(0, edges[0], x[edges[1]] * self.shares(x, edges)[:, None])
```

```python
def new_friends(pairs: torch.Tensor, x: torch.Tensor, rounds: int = 150, seed: int = 0) -> tuple[float, float]:
    """Hides a tenth of the friendships and learns who fits together.
    Returns how often a hidden friendship gets more points than a pair of strangers, before and after learning."""
    torch.manual_seed(seed)
    n, mix = len(x), torch.randperm(pairs.shape[1])
    hidden, seen = pairs[:, mix[: len(mix) // 10]], pairs[:, mix[len(mix) // 10 :]]
    edges, net = both_ways(seen, n), GraphNet(Average, outputs=16)
    strangers = torch.randint(n, (2, 2000))

    def points(z: torch.Tensor, who: torch.Tensor) -> torch.Tensor:
        return (z[who[0]] * z[who[1]]).sum(1)

    @torch.no_grad()
    def exam() -> float:
        net.eval()
        z = net(x, edges)
        net.train()
        return (points(z, hidden)[:, None] > points(z, strangers)[None]).float().mean().item()
    before = exam()
    way = torch.optim.Adam(net.parameters(), 0.01, weight_decay=0.001)
    for _ in range(rounds):
        way.zero_grad()
        z = net(x, edges)
        marks = torch.cat([points(z, seen), points(z, torch.randint(n, seen.shape))])
        truth = torch.cat([torch.ones(seen.shape[1]), torch.zeros(seen.shape[1])])
        nn.functional.binary_cross_entropy_with_logits(marks, truth).backward()
        way.step()
    return before, exam()
```

| File | What is in it |
| --- | --- |
| [friends.py](friends.py) | Graph networks with PyTorch: only real friendships are stored, friends count differently, and new friendships are predicted. |
| [demo.py](demo.py) | Follows a large school: only real friendships are stored, and the library suggests new friends. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_friends.py](test_friends.py) | Tests of the layers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A friendship is only stored in one direction | Store both ways, or only one of them listens |
| Hidden friendships are still used for listening | Then the exam has been seen before |
| Attention because it sounds better | Compare it with the plain average first. Here, the average wins. |

## When to use it, and when not

- **Yes:** Large networks of people, streets or molecules
- **No:** Millions of points at once on a small machine: take a few neighbours of each, at random

## Try it yourself

1. A school has 600 pupils and 1,484 friendships. How long is the list?

   <details><summary>Answer</summary>

   2 · 1,484 + 600 = 3,568, because everybody also hears themselves.

   </details>

2. Random strangers might be friends after all. Is that bad?

   <details><summary>Answer</summary>

   Rarely. In a large network, nearly all random pairs are strangers.

   </details>

3. What does 50% mean when friends are compared with strangers?

   <details><summary>Answer</summary>

   Tossing a coin.

   </details>

## Sources

- Hamilton, Ying and Leskovec, *GraphSAGE*, 2017; Veličković and others, *Graph Attention Networks*, 2018; Kipf and Welling, *Variational Graph Auto-Encoders*, 2016.

## The same, written in another way

- [10-graph-network-v1](../10-graph-network-v1): by hand

---

Neural networks. [All projects](../../index.md)
