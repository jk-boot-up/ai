"""Training a whole network without remembering anybody: every person may only pull a little, and then there is noise."""

import logging
import warnings

import numpy as np
import torch
from opacus import PrivacyEngine
from sklearn.datasets import load_digits
from torch import nn
from torch.nn.functional import cross_entropy
from torch.utils.data import DataLoader, TensorDataset

warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)


def people(n: int = 600, seed: int = 0) -> tuple[torch.Tensor, ...]:
    """Everybody has given one handwritten digit. Every tenth label is wrong, and that is the secret which only this person has.
    The first half is used for training, and the other half is never shown to the network."""
    d, rng = load_digits(), np.random.default_rng(seed)
    order = rng.permutation(len(d.target))[: 2 * n + 500]
    x, y = torch.tensor(d.data[order] / 16, dtype=torch.float32), torch.tensor(d.target[order])
    odd = torch.tensor(rng.random(len(y)) < 0.1)
    told = torch.where(odd, (y + torch.tensor(rng.integers(1, 10, len(y)))) % 10, y)
    return x[:n], told[:n], x[n : 2 * n], told[n : 2 * n], x[2 * n :], y[2 * n :]


def network() -> nn.Sequential:
    torch.manual_seed(0)
    return nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))


def learn(x: torch.Tensor, y: torch.Tensor, rounds: int = 200) -> nn.Sequential:
    """The usual way: it goes on until it knows everything by heart."""
    torch.set_num_threads(1)
    net = network()
    step = torch.optim.Adam(net.parameters(), lr=0.01)
    for _ in range(rounds):
        step.zero_grad()
        cross_entropy(net(x), y).backward()
        step.step()
    return net.eval()


def learn_privately(x: torch.Tensor, y: torch.Tensor, noise: float, rounds: int = 20, pull: float = 1.0) -> tuple[nn.Module, float]:
    """The library looks at each person separately, cuts off whoever pulls too hard, and adds noise. In the end, it says how much could have leaked out."""
    torch.set_num_threads(1)
    net, g = network(), torch.Generator().manual_seed(0)
    step = torch.optim.SGD(net.parameters(), lr=0.5)
    engine = PrivacyEngine(accountant="rdp")
    net, step, handfuls = engine.make_private(
        module=net,
        optimizer=step,
        data_loader=DataLoader(TensorDataset(x, y), batch_size=60),
        noise_multiplier=noise,
        max_grad_norm=pull,
        noise_generator=g,
        poisson_sampling=True,
    )
    torch.manual_seed(1)
    for _ in range(rounds):
        for bx, by in handfuls:
            if len(bx):
                step.zero_grad()
                cross_entropy(net(bx), by).backward()
                step.step()
    return net.eval(), float(engine.get_epsilon(delta=1e-3))


def right(net: nn.Module, x: torch.Tensor, y: torch.Tensor) -> float:
    with torch.no_grad():
        return float((net(x).argmax(1) == y).float().mean())


def surprise(net: nn.Module, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    with torch.no_grad():
        return cross_entropy(net(x), y, reduction="none")


def spy(net: nn.Module, inside: tuple, outside: tuple) -> float:
    """Was this person among the training data? The spy takes one from inside and one from outside, and points to the one that surprises the network less.
    50 in 100 means that they are only guessing."""
    a, b = surprise(net, *inside), surprise(net, *outside)
    return float(((a[:, None] < b[None]).float() + 0.5 * (a[:, None] == b[None]).float()).mean())
