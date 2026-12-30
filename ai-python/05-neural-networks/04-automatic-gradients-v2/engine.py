"""The same engine in PyTorch: whole tables remember how they were made, and send their slopes back."""

from collections.abc import Callable

import torch


def profit(price: torch.Tensor, lemons: torch.Tensor) -> torch.Tensor:
    """The lemonade stand, for one price or for a thousand at once."""
    guests = 40 - price * 10 + lemons * 4
    return guests * (price - lemons * 0.3)


def slopes(f: Callable[..., torch.Tensor], *values: float | list[float]) -> list[torch.Tensor]:
    """The slope of f for each input."""
    inputs = [torch.tensor(v, dtype=torch.float64, requires_grad=True) for v in values]
    f(*inputs).sum().backward()
    return [i.grad for i in inputs]


def climb(price: float, lemons: float, steps: int, rate: float = 0.02) -> tuple[float, float, float]:
    """Walks uphill with the slopes, and never puts more than six lemons into a jug."""
    p, n = (torch.tensor(v, dtype=torch.float64, requires_grad=True) for v in (price, lemons))
    for _ in range(steps):
        profit(p, n).backward()
        with torch.no_grad():                       # these steps are not part of the formula
            p += rate * p.grad
            n += rate * n.grad
            n.clamp_(0, 6)
        p.grad, n.grad = None, None                 # otherwise the next slopes would be added on top
    return p.item(), n.item(), profit(p, n).item()


class Doubt(torch.autograd.Function):
    """A rule of our own: rounds on the way forwards, and pretends on the way back that nothing was rounded."""

    @staticmethod
    def forward(ctx, x: torch.Tensor) -> torch.Tensor:
        return x.round()

    @staticmethod
    def backward(ctx, slope: torch.Tensor) -> torch.Tensor:
        return slope


def second_slope(f: Callable[[torch.Tensor], torch.Tensor], x: float) -> tuple[float, float]:
    """The slope, and the slope of the slope."""
    v = torch.tensor(x, dtype=torch.float64, requires_grad=True)
    (first,) = torch.autograd.grad(f(v), v, create_graph=True)
    (second,) = torch.autograd.grad(first, v)
    return first.item(), second.item()


def remembered(result: torch.Tensor) -> list[str]:
    """The names of the rules behind a result, from the end to the beginning."""
    names, waiting, seen = [], [result.grad_fn], set()
    while waiting:
        node = waiting.pop(0)
        if node is None or node in seen:
            continue
        seen.add(node)
        names.append(type(node).__name__.replace("Backward0", ""))
        waiting.extend(n for n, _ in node.next_functions)
    return names
