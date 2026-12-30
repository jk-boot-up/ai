"""Which points of a photo are road? A network that first looks from far away, and then draws exactly."""

import torch
from torch import nn

SIZE = 32


def drive(n: int, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
    """Photos through the windscreen: a grey road that gets narrower, with thin white lines, meadows, sky and lamp posts.
    The road is exactly as grey as the sky."""
    g = torch.Generator().manual_seed(seed)
    rnd = lambda a, b: (a + (b - a) * torch.rand(n, generator=g))[:, None, None]  # noqa: E731
    y, x = torch.meshgrid(torch.arange(SIZE).float(), torch.arange(SIZE).float(), indexing="ij")
    top, goal, foot, near, bend = rnd(8, 14), rnd(8, 24), rnd(10, 22), rnd(9, 15), rnd(-6, 6)
    depth = ((y - top) / (SIZE - top)).clamp(0, 1)
    middle = goal + (foot - goal) * depth + bend * (depth * (1 - depth)) * 2
    road = (y >= top) & ((x - middle).abs() <= 1 + (near - 1) * depth)
    pic = torch.where(road | (y < top), torch.tensor(0.5), torch.tensor(0.3)).repeat(1, 1, 1)
    pic = torch.where(road & ((x - middle).abs() < 0.8) & (y % 6 < 3), torch.tensor(0.95), pic)
    post = rnd(0, SIZE).long()
    pole = ((x - post).abs() < 1) & (y > 6) & (y < 24)
    pic = torch.where(pole, torch.tensor(0.1), pic) + 0.09 * torch.randn(n, SIZE, SIZE, generator=g)
    return pic.clamp(0, 1)[:, None], (road & ~pole).float()[:, None]


def pair(a: int, b: int) -> nn.Sequential:
    return nn.Sequential(nn.Conv2d(a, b, 3, padding=1), nn.BatchNorm2d(b), nn.ReLU(), nn.Conv2d(b, b, 3, padding=1), nn.BatchNorm2d(b), nn.ReLU())


class Painter(nn.Module):
    """Down: smaller and smaller, to see the whole. Up: larger again, to draw. The bridges bring back the fine details."""

    def __init__(self, bridges: bool = True, width: int = 8, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.bridges, w = bridges, width
        self.down = nn.ModuleList([pair(1, w), pair(w, 2 * w), pair(2 * w, 4 * w)])
        self.bottom = pair(4 * w, 4 * w)
        self.up = nn.ModuleList([pair(8 * w, 2 * w), pair(4 * w, w), pair(2 * w, w)])
        self.answer = nn.Conv2d(w, 1, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        fine = []
        for d in self.down:
            x = d(x)
            fine.append(x)
            x = nn.functional.max_pool2d(x, 2)
        x = self.bottom(x)
        for u in self.up:
            x, kept = nn.functional.interpolate(x, scale_factor=2), fine.pop()
            x = u(torch.cat([x, kept if self.bridges else torch.zeros_like(kept)], 1))
        return self.answer(x)


class OnlyLight(nn.Module):
    """Decides about each point only from its own brightness."""

    def __init__(self) -> None:
        super().__init__()
        torch.manual_seed(0)
        self.net = nn.Sequential(nn.Conv2d(1, 16, 1), nn.ReLU(), nn.Conv2d(16, 16, 1), nn.ReLU(), nn.Conv2d(16, 1, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


def learn(net: nn.Module, X: torch.Tensor, Y: torch.Tensor, rounds: int = 5, rate: float = 0.01, seed: int = 0) -> list[float]:
    way, g, history = torch.optim.AdamW(net.parameters(), rate), torch.Generator().manual_seed(seed), []
    net.train()
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(X), generator=g).split(16):
            way.zero_grad()
            loss = nn.functional.binary_cross_entropy_with_logits(net(X[part]), Y[part])
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        history.append(total / len(X))
    return history


@torch.no_grad()
def paint(net: nn.Module, X: torch.Tensor) -> torch.Tensor:
    net.eval()
    return net(X) > 0


def points_right(said: torch.Tensor, true: torch.Tensor) -> float:
    return (said == (true > 0)).float().mean().item()


def fit(said: torch.Tensor, true: torch.Tensor) -> float:
    """The road that both agree on, divided by everything that one of them calls road."""
    true = true > 0
    return ((said & true).sum() / (said | true).sum().clamp(1)).item()


def border(true: torch.Tensor) -> torch.Tensor:
    """The points right next to the edge of the road, where it is hard."""
    t = (true > 0).float()
    return nn.functional.max_pool2d(t, 3, 1, 1) != -nn.functional.max_pool2d(-t, 3, 1, 1)
