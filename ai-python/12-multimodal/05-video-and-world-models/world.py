"""Guessing what happens next in a small world: a network watches short films of a ball, and then dreams on by itself."""

import torch
from torch import nn

SIZE = 12                                            # the world has 12 by 12 dots
BRIGHT = 3.77                                        # a ball is this bright in total


def film(n: int, length: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """A ball flies through a room, and bounces off the walls. Somebody may push it: left, right, or not at all.
    Returns the pictures (n, length, dots), the pushes, and where the ball really is."""
    g = torch.Generator().manual_seed(seed)
    place, speed = torch.rand(n, 2, generator=g) * 7 + 2, torch.rand(n, 2, generator=g) * 1.6 - 0.8
    push = torch.randint(-1, 2, (n, length), generator=g) * (torch.rand(n, length, generator=g) < 0.3)
    where = []
    for t in range(length):
        where.append(place)
        speed = torch.stack([(speed[:, 0] + 0.35 * push[:, t]).clamp(-1, 1), speed[:, 1]], 1)
        place = place + speed
        out = (place < 1.5) | (place > SIZE - 2.5)
        speed = torch.where(out, -speed, speed)
        place = torch.where(place < 1.5, 3 - place, torch.where(place > SIZE - 2.5, 2 * (SIZE - 2.5) - place, place))
    where = torch.stack(where, 1)
    return paint(where), push.float(), where


def paint(where: torch.Tensor) -> torch.Tensor:
    """Draws a soft ball at each place."""
    at = torch.arange(SIZE, dtype=torch.float32)
    x, y = where[..., 0, None], where[..., 1, None]
    across, down = (-((at - x) ** 2) / 1.2).exp(), (-((at - y) ** 2) / 1.2).exp()
    return (down[..., :, None] * across[..., None, :]).flatten(-2)


def find(picture: torch.Tensor) -> torch.Tensor:
    """Where is the ball in this picture? The middle of everything that is bright."""
    p = picture.clamp_min(0).unflatten(-1, (SIZE, SIZE)) ** 2
    p = p / p.sum((-2, -1), keepdim=True).clamp_min(1e-6)
    at = torch.arange(SIZE, dtype=torch.float32)
    return torch.stack([(p.sum(-2) * at).sum(-1), (p.sum(-1) * at).sum(-1)], -1)


class World(nn.Module):
    """Eye: a picture becomes a few numbers. Memory: what has happened so far, and what somebody does. Hand: draws the next picture."""

    def __init__(self, memory: int = 96, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.eye = nn.Sequential(nn.Linear(SIZE * SIZE, 128), nn.ReLU(), nn.Linear(128, 32))
        self.memory = nn.GRUCell(33, memory)
        self.hand = nn.Sequential(nn.Linear(memory, 128), nn.ReLU(), nn.Linear(128, SIZE * SIZE))

    def forward(self, seen: torch.Tensor, push: torch.Tensor, more: int = 0) -> torch.Tensor:
        """Watches the pictures, and guesses the next one each time. After that, it dreams on for `more` steps: it takes its own guess for the real picture.
        `push` holds the pushes for all steps, also for those of the dream."""
        h, out = torch.zeros(len(seen), self.memory.hidden_size), []
        for t in range(seen.shape[1] + more):
            x = seen[:, t] if t < seen.shape[1] else out[-1]
            h = self.memory(torch.cat([self.eye(x), push[:, t, None]], 1), h)
            out.append(self.hand(h).softmax(1) * BRIGHT)      # shares: where could the ball be?
        return torch.stack(out, 1)


def learn(net: World, steps: int = 900, dream: bool = True, rate: float = 0.003) -> None:
    """Watches films. With `dream`, it also practises going on by itself for several steps."""
    way = torch.optim.AdamW(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        see, more = (5, 7) if dream and i > steps // 3 else (11, 0)
        x, push, _ = film(64, 13, seed=1000 + i)
        guess = net(x[:, :see], push, more)
        way.zero_grad()
        (-(x[:, 1 : guess.shape[1] + 1] * (guess + 1e-6).log()).sum(2).mean()).backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        way.step()
        plan.step()


@torch.no_grad()
def off(net: World, more: int, see: int = 5, n: int = 200) -> list[float]:
    """How many dots is the dreamed ball away from the real one, after each step of the dream?"""
    x, push, where = film(n, see + more + 1, seed=1)
    guess = find(net(x[:, :see], push, more)[:, see - 1 : see - 1 + more])
    return (guess - where[:, see : see + more]).norm(dim=2).mean(0).tolist()


@torch.no_grad()
def straight_on(more: int, see: int = 5, n: int = 200) -> list[float]:
    """For comparison: the ball simply goes on as it did last, and knows neither walls nor pushes."""
    _, _, where = film(n, see + more + 1, seed=1)
    speed = where[:, see - 1] - where[:, see - 2]
    guess = where[:, see - 1, None] + speed[:, None] * torch.arange(1, more + 1)[None, :, None]
    return (guess - where[:, see : see + more]).norm(dim=2).mean(0).tolist()


@torch.no_grad()
def plan_ahead(net: World, seen: torch.Tensor, before: torch.Tensor, goal: float, more: int = 6, tries: int = 200, seed: int = 0) -> torch.Tensor:
    """Dreams through many different sequences of pushes, and chooses the one after which the ball is closest to the goal (measured from left to right)."""
    g = torch.Generator().manual_seed(seed)
    ideas = torch.randint(-1, 2, (tries, more), generator=g).float()
    ideas[0] = 0
    end = find(net(seen.expand(tries, -1, -1), torch.cat([before.expand(tries, -1), ideas], 1), more)[:, -1])[:, 0]
    return ideas[(end - goal).abs().argmin()]


def really(where: torch.Tensor, speed: torch.Tensor, push: torch.Tensor) -> torch.Tensor:
    """What would really happen after these pushes?"""
    x, v = where.clone(), speed.clone()
    for p in push:
        v[0] = (v[0] + 0.35 * p).clamp(-1, 1)
        x = x + v
        for k in range(2):
            if x[k] < 1.5:
                x[k], v[k] = 3 - x[k], -v[k]
            elif x[k] > SIZE - 2.5:
                x[k], v[k] = 2 * (SIZE - 2.5) - x[k], -v[k]
    return x


def show(picture: torch.Tensor) -> list[str]:
    return ["".join(" .oO"[min(int(v * 4), 3)] for v in row).rstrip() or "." for row in picture.view(SIZE, SIZE).clamp(0, 0.99).tolist()]
