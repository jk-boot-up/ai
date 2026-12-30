"""Dropout and normalisation with PyTorch, and the switch that everybody forgets."""

import torch
from sklearn.datasets import load_digits
from torch import nn


def digits(known: int = 300, seed: int = 0) -> tuple[torch.Tensor, ...]:
    """Only a few digits to learn from, and 1,000 for the exam."""
    X, y = load_digits(return_X_y=True)
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))
    X, y = torch.tensor(X / 16, dtype=torch.float32)[order], torch.tensor(y)[order]
    return X[:known], y[:known], X[-1000:], y[-1000:]


def reader(norm: str = "none", share: float = 0.0, depth: int = 3, width: int = 128, seed: int = 0) -> nn.Sequential:
    """Each hidden layer: weigh, make equally loud, bend, send some home."""
    torch.manual_seed(seed)
    layers: list[nn.Module] = []
    for i in range(depth):
        layers.append(nn.Linear(64 if i == 0 else width, width))
        layers += {"none": [], "batch": [nn.BatchNorm1d(width)], "layer": [nn.LayerNorm(width)]}[norm]
        layers += [nn.ReLU(), nn.Dropout(share)]
    return nn.Sequential(*layers, nn.Linear(width, 10))


def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 30, batch: int = 32, rate: float = 0.05, seed: int = 0) -> list[float]:
    way = torch.optim.SGD(net.parameters(), lr=rate, momentum=0.9)
    g = torch.Generator().manual_seed(seed)
    history = []
    net.train()
    for _ in range(rounds):
        total, count = 0.0, 0
        for part in torch.randperm(len(y), generator=g).split(batch):
            if len(part) < 2:
                continue                            # one example alone has no spread
            way.zero_grad()
            loss = nn.functional.cross_entropy(net(X[part]), y[part])
            loss.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 5.0)
            way.step()
            total, count = total + loss.item(), count + 1
        history.append(total / count)
    return history


@torch.no_grad()
def right(net: nn.Module, X: torch.Tensor, y: torch.Tensor, exam: bool = True) -> float:
    """`exam` is the switch: False leaves the network in learning mode, which is a common mistake."""
    net.train(not exam)
    return (net(X).argmax(1) == y).float().mean().item()


@torch.no_grad()
def doubts(net: nn.Module, x: torch.Tensor, times: int = 200) -> tuple[float, float]:
    """Asks the same network many times while some neurons stay at home. If they do not agree, it is not sure.
    Returns the average share of the favourite, and how often it wins."""
    torch.manual_seed(0)
    net.eval()
    for m in net.modules():
        if isinstance(m, nn.Dropout):
            m.train()                               # only the players change, the norms stay as in the match
    p = torch.stack([net(x[None]).softmax(1)[0] for _ in range(times)])
    favourite = int(p.mean(0).argmax())
    return p[:, favourite].mean().item(), (p.argmax(1) == favourite).float().mean().item()
