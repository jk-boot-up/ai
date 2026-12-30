"""Graph networks with PyTorch: only real friendships are stored, friends count differently, and new friendships are predicted."""

import torch
from torch import nn


def school(n: int = 600, friends: float = 5.0, loyal: float = 0.8, noise: float = 2.0, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Friendships as two rows (who, with whom), hints and interests. `loyal` is the share of friends with the same interest."""
    g = torch.Generator().manual_seed(seed)
    y = torch.arange(n) % 3
    a = torch.randint(n, (int(n * friends / 2),), generator=g)
    same = torch.rand(len(a), generator=g) < loyal
    b = torch.randint(n // 3, (len(a),), generator=g) * 3
    b = b + torch.where(same, y[a], (y[a] + torch.randint(1, 3, (len(a),), generator=g)) % 3)
    keep = a != b
    pairs = torch.unique(torch.stack([torch.minimum(a, b), torch.maximum(a, b)])[:, keep], dim=1)
    hints = torch.randn(3, 6, generator=g)[y] + noise * torch.randn(n, 6, generator=g)
    return pairs, hints, y


def both_ways(pairs: torch.Tensor, n: int) -> torch.Tensor:
    """Every friendship in both directions, and everybody with themselves."""
    self_ = torch.arange(n).expand(2, n)
    return torch.cat([pairs, pairs.flip(0), self_], dim=1)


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


class GraphNet(nn.Module):
    def __init__(self, layer: type[nn.Module], inputs: int = 6, hidden: int = 16, outputs: int = 3) -> None:
        super().__init__()
        self.first, self.second = layer(inputs, hidden), layer(hidden, outputs)

    def forward(self, x: torch.Tensor, edges: torch.Tensor) -> torch.Tensor:
        return self.second(nn.functional.dropout(self.first(x, edges).relu(), 0.3, self.training), edges)


def guess_interests(layer: type[nn.Module], pairs: torch.Tensor, x: torch.Tensor, y: torch.Tensor, known: torch.Tensor,
                    alone: bool = False, rounds: int = 100, seed: int = 0) -> float:
    """Learns from the known pupils, and returns the share of the others that is guessed right."""
    torch.manual_seed(seed)
    edges = both_ways(pairs[:, :0] if alone else pairs, len(x))
    net = GraphNet(layer)
    way = torch.optim.Adam(net.parameters(), 0.01, weight_decay=0.005)
    for _ in range(rounds):
        way.zero_grad()
        nn.functional.cross_entropy(net(x, edges)[known], y[known]).backward()
        way.step()
    net.eval()
    with torch.no_grad():
        return (net(x, edges).argmax(1) == y)[~known].float().mean().item()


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
