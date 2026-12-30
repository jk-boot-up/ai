"""A model that already knows pictures learns to tell your two pets apart, from only a few photos."""

import copy

import torch
from torch import nn

SIZE = 24
KINDS = ("round face", "pointed ears", "round ears", "long ears", "a hat", "horns", "a beard", "glasses", "a mane", "a beak")


def ball(cx: torch.Tensor, cy: torch.Tensor, rx: float | torch.Tensor, ry: float | torch.Tensor) -> torch.Tensor:
    """Soft ovals, one for each picture."""
    t = torch.linspace(-1, 1, SIZE)
    y, x = torch.meshgrid(t, t, indexing="ij")
    d = ((x[None] - cx[:, None, None]) / torch.as_tensor(rx).view(-1, 1, 1)) ** 2 + ((y[None] - cy[:, None, None]) / torch.as_tensor(ry).view(-1, 1, 1)) ** 2
    return ((1 - d) * 6).sigmoid()


def draw(kind: torch.Tensor, g: torch.Generator, also: int = 0, noise: float = 0.2) -> torch.Tensor:
    """Draws faces. `kind` says what each of them has, and `also` is something that all of them have in addition."""
    n = len(kind)
    r = lambda a: (torch.rand(n, generator=g) * 2 - 1) * a  # noqa: E731
    cx, cy, s = r(0.18), 0.1 + r(0.15), 0.5 + r(0.08)
    fur = 0.55 + r(0.2)
    face = ball(cx, cy, s, s)
    pic = face * fur[:, None, None]

    def add(where: list[int], dx: float, dy: float, rx: float, ry: float, light: float, both: bool = True) -> None:
        nonlocal pic
        on = (torch.isin(kind, torch.tensor(where)) | (also in where)).float()[:, None, None]
        for side in (-1, 1) if both else (1,):
            shape = ball(cx + side * dx * s, cy + dy * s, rx * s, ry * s) * on
            pic = pic * (1 - shape) + shape * light
    add([1], 0.6, -1.0, 0.22, 0.5, 0.95)
    add([2], 0.8, -0.8, 0.4, 0.4, 0.95)
    add([3], 1.0, 0.1, 0.22, 0.8, 0.95)
    add([4], 0.0, -1.1, 0.8, 0.3, 1.0, both=False)
    add([5], 0.35, -1.2, 0.1, 0.5, 1.0)
    add([6], 0.0, 0.9, 0.5, 0.45, 1.0, both=False)
    add([7], 0.4, -0.15, 0.36, 0.36, 1.0)
    add([8], 0.9, 0.0, 0.3, 1.0, 0.25)
    add([9], 0.0, 0.35, 0.18, 0.5, 1.0, both=False)
    for side in (-1, 1):
        pic = pic * (1 - ball(cx + side * 0.38 * s, cy - 0.15 * s, 0.13 * s, 0.13 * s))
    return (pic + noise * torch.randn(n, SIZE, SIZE, generator=g)).clamp(0, 1)[:, None]


def many_faces(n: int, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
    """The large collection: ten kinds of faces."""
    g = torch.Generator().manual_seed(seed)
    y = torch.arange(n) % 10
    return draw(y, g), y


def your_pets(n: int, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
    """Your two pets, on bad photos. Both have a white beard. Mimi has pointed ears, and Momo has round ones.
    Nothing like them was in the collection."""
    g = torch.Generator().manual_seed(seed)
    y = torch.arange(n) % 2
    return draw(y + 1, g, also=6, noise=0.35), y


def model(answers: int, seed: int = 0) -> nn.Sequential:
    """The body finds features, and the head decides."""
    torch.manual_seed(seed)
    body = nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.BatchNorm2d(16), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten())
    return nn.Sequential(body, nn.Linear(32 * 9, answers))


def adapt(old: nn.Sequential, answers: int, seed: int = 0) -> nn.Sequential:
    """Takes over the body, and gives it a new head."""
    torch.manual_seed(seed)
    new = copy.deepcopy(old)
    new[1] = nn.Linear(old[1].in_features, answers)
    return new


def learn(net: nn.Sequential, X: torch.Tensor, y: torch.Tensor, rounds: int, head: float = 0.003, body: float = 0.003, seed: int = 0) -> None:
    """`head` and `body` are the step sizes. With body = 0, the body is frozen: its weights and its averages stay as they are."""
    for p in net[0].parameters():
        p.requires_grad = body > 0
    groups = [{"params": net[1].parameters(), "lr": head}] + ([{"params": net[0].parameters(), "lr": body}] if body else [])
    way, g = torch.optim.AdamW(groups, weight_decay=0.01), torch.Generator().manual_seed(seed)
    for _ in range(rounds):
        net.train()
        if not body:
            net[0].eval()
        for part in torch.randperm(len(y), generator=g).split(32):
            way.zero_grad()
            nn.functional.cross_entropy(net(X[part]), y[part]).backward()
            way.step()


@torch.no_grad()
def right(net: nn.Module, X: torch.Tensor, y: torch.Tensor) -> float:
    net.eval()
    return (net(X).argmax(1) == y).float().mean().item()
