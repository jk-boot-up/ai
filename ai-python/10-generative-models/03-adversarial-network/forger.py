"""A forger against an expert: one paints digits, and the other has to find out which ones are false."""

import numpy as np
import torch
from sklearn.datasets import load_digits
from torch import nn


def digits() -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """1,797 handwritten digits with 8 by 8 points, already on this computer. Returns training and test."""
    x, y = load_digits(return_X_y=True)
    order = np.random.default_rng(0).permutation(len(x))
    x, y = torch.tensor(x[order] / 16, dtype=torch.float32), torch.tensor(y[order])
    return x[:1400], y[:1400], x[1400:], y[1400:]


def side_by_side(*pictures: torch.Tensor) -> str:
    """Draws several pictures next to each other with letters."""
    rows = [["".join(" .:oO#"[int(min(max(v, 0), 0.999) * 6)] * 2 for v in row) for row in p.view(8, 8).tolist()] for p in pictures]
    return "\n".join(("  " + "   ".join(r)).rstrip() for r in zip(*rows, strict=True))


class Judge:
    """A strict judge with a file of real digits. A picture counts as clear if it is as close to its most similar real one as real ones are to each other."""

    def __init__(self, x: torch.Tensor, y: torch.Tensor) -> None:
        self.x, self.y = x, y
        d = torch.cdist(x, x).fill_diagonal_(torch.inf)
        self.usual = d.min(1).values.quantile(0.9)

    def sees(self, z: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """For each picture: is it clear, and which digit is it most similar to?"""
        d = torch.cdist(z, self.x).min(1)
        return d.values < self.usual, self.y[d.indices]

    def report(self, z: torch.Tensor) -> tuple[float, int]:
        """The share of clear pictures, and how many different digits are among them (at least one in a hundred)."""
        clear, which = self.sees(z)
        return clear.float().mean().item(), int((torch.bincount(which[clear], minlength=10) >= len(z) / 100).sum())


def forger(chance: int = 16, seed: int = 0) -> nn.Sequential:
    """Turns a handful of random numbers into a picture. It never gets to see a real digit."""
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(chance, 128), nn.BatchNorm1d(128), nn.ReLU(), nn.Linear(128, 128), nn.BatchNorm1d(128), nn.ReLU(),
                         nn.Linear(128, 64), nn.Sigmoid())


def expert(seed: int = 1) -> nn.Sequential:
    """Looks at a picture and gives points: positive for real, negative for false."""
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(64, 128), nn.LeakyReLU(0.2), nn.Dropout(0.3), nn.Linear(128, 128), nn.LeakyReLU(0.2), nn.Dropout(0.3), nn.Linear(128, 1))


def paint(f: nn.Module, n: int, seed: int = 0) -> torch.Tensor:
    f.eval()
    with torch.no_grad():
        out = f(torch.randn(n, f[0].in_features, generator=torch.Generator().manual_seed(seed)))
    f.train()
    return out


def duel(f: nn.Module, e: nn.Module, x: torch.Tensor, steps: int = 3000, rate: float = 0.0004, expert_rate: float = 0.0004, watch: int = 500,
         judge: Judge | None = None) -> list[tuple[int, float, float, int]]:
    """In turn: the expert learns to tell real from false, and the forger learns to be taken for real.
    Returns now and then how often the expert is right, how many pictures the judge finds clear, and how many different digits there are."""
    torch.manual_seed(2)
    wf, we = (torch.optim.Adam(n.parameters(), r, betas=(0.5, 0.99)) for n, r in ((f, rate), (e, expert_rate)))
    points, history = nn.functional.binary_cross_entropy_with_logits, []
    for i in range(1, steps + 1):
        real = x[torch.randint(len(x), (64,))]
        false = f(torch.randn(64, f[0].in_features))
        a, b = e(real), e(false.detach())
        we.zero_grad()
        (points(a, torch.full_like(a, 0.9)) + points(b, torch.zeros_like(b))).backward()
        we.step()
        c = e(false)
        wf.zero_grad()
        points(c, torch.ones_like(c)).backward()             # the forger wants the expert to say: real
        wf.step()
        if judge and i % watch == 0:
            e.eval()
            with torch.no_grad():
                z = paint(f, 1000)
                right = ((e(x[:1000]) > 0).float().mean() + (e(z) < 0).float().mean()) / 2
            e.train()
            history.append((i, right.item(), *judge.report(z)))
    return history
