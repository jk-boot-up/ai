"""Finds cars in a street: where they are, how large they are, and how sure the network is."""

import torch
from torch import nn

SIZE, CELLS = 48, 6
CELL = SIZE // CELLS


def street(n: int, seed: int) -> tuple[torch.Tensor, list[torch.Tensor]]:
    """Draws streets with up to three cars, and some bins and trees that are no cars. A box is: middle x, middle y, width, height."""
    g = torch.Generator().manual_seed(seed)
    num = lambda a, b: a + (b - a) * torch.rand(1, generator=g).item()  # noqa: E731
    pics, boxes = 0.35 + 0.08 * torch.randn(n, 1, SIZE, SIZE, generator=g), []
    for p in pics:
        found: list[list[float]] = []
        p[0, : int(num(4, 10))] += 0.3                                        # the sky
        for _ in range(int(torch.randint(1, 4, (1,), generator=g))):
            w = num(11, 18)
            h = w * num(0.5, 0.6)
            x, y = num(w / 2 + 1, SIZE - w / 2 - 1), num(16, SIZE - h / 2 - 1)
            if any(abs(x - a) < (w + c) / 2 and abs(y - b) < (h + d) / 2 for a, b, c, d in found):
                continue
            found.append([x, y, w, h])
            left, top, light = int(x - w / 2), int(y - h / 2), num(0.7, 1.0)
            wide, high = int(w), int(h)
            p[0, top + high // 2 : top + high - 1, left : left + wide] = light                       # the body
            p[0, top : top + high // 2, left + wide // 4 : left + wide - wide // 4] = light - 0.2    # the roof
            for wheel in (left + wide // 6, left + wide - wide // 6 - 3):
                p[0, top + high - 2 : top + high + 1, wheel : wheel + 3] = 0
        for _ in range(3):                                                    # bins and trees
            x, y = int(num(0, SIZE - 4)), int(num(12, SIZE - 12))
            if all(abs(x + 2 - a) > c / 2 + 3 or abs(y + 5 - b) > d / 2 + 6 for a, b, c, d in found):
                p[0, y : y + 10, x : x + 4] = num(0.6, 0.9)
        boxes.append(torch.tensor(found))
    return pics.clamp(0, 1), boxes


def overlap(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """For every box of a and every box of b: the shared area, divided by the area of both together."""
    (ax, ay, aw, ah), (bx, by, bw, bh) = a[:, None].unbind(2), b[None].unbind(2)
    w = (torch.minimum(ax + aw / 2, bx + bw / 2) - torch.maximum(ax - aw / 2, bx - bw / 2)).clamp(0)
    h = (torch.minimum(ay + ah / 2, by + bh / 2) - torch.maximum(ay - ah / 2, by - bh / 2)).clamp(0)
    return w * h / (aw * ah + bw * bh - w * h)


def answers(boxes: list[torch.Tensor]) -> torch.Tensor:
    """What each cell should say: is the middle of a car in me, where exactly, and how large is the car?"""
    t = torch.zeros(len(boxes), 5, CELLS, CELLS)
    for i, found in enumerate(boxes):
        for x, y, w, h in found.tolist():
            c, r = int(x // CELL), int(y // CELL)
            t[i, :, r, c] = torch.tensor([1, x / CELL - c, y / CELL - r, w / SIZE, h / SIZE])
    return t


class Finder(nn.Module):
    """Three times smaller by half, and then five numbers for each cell of the street."""

    def __init__(self, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)

        def part(a: int, b: int) -> list[nn.Module]:
            return [nn.Conv2d(a, b, 3, padding=1), nn.BatchNorm2d(b), nn.ReLU(), nn.MaxPool2d(2)]
        self.body = nn.Sequential(*part(1, 16), *part(16, 32), *part(32, 48), nn.Conv2d(48, 48, 3, padding=1), nn.ReLU(), nn.Conv2d(48, 5, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.body(x)


def loss(out: torch.Tensor, truth: torch.Tensor) -> torch.Tensor:
    """Every cell is asked whether it has a car. Only cells that have one are asked where it is."""
    there = truth[:, 0] > 0
    sure = nn.functional.binary_cross_entropy_with_logits(out[:, 0], truth[:, 0], pos_weight=torch.tensor(3.0))
    where = nn.functional.mse_loss(out[:, 1:].sigmoid().permute(0, 2, 3, 1)[there], truth[:, 1:].permute(0, 2, 3, 1)[there])
    return sure + 5 * where


def learn(net: nn.Module, X: torch.Tensor, boxes: list[torch.Tensor], rounds: int = 12, rate: float = 0.01, seed: int = 0) -> list[float]:
    truth, way = answers(boxes), torch.optim.AdamW(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds * -(-len(X) // 32))
    g, history = torch.Generator().manual_seed(seed), []
    net.train()
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(X), generator=g).split(32):
            way.zero_grad()
            wrong = loss(net(X[part]), truth[part])
            wrong.backward()
            way.step()
            plan.step()
            total += wrong.item() * len(part)
        history.append(total / len(X))
    return history


def boxes_of(out: torch.Tensor, least: float) -> tuple[torch.Tensor, torch.Tensor]:
    """Turns the numbers of all cells into boxes, and keeps those that are sure enough."""
    sure, rest = out[0].sigmoid(), out[1:].sigmoid()
    r, c = torch.meshgrid(torch.arange(CELLS), torch.arange(CELLS), indexing="ij")
    all_ = torch.stack([(c + rest[0]) * CELL, (r + rest[1]) * CELL, rest[2] * SIZE, rest[3] * SIZE], -1).view(-1, 4)
    keep = sure.flatten() >= least
    return all_[keep], sure.flatten()[keep]


def only_the_best(boxes: torch.Tensor, sure: torch.Tensor, most: float = 0.3) -> list[int]:
    """If several boxes lie on the same car, only the surest one stays."""
    kept: list[int] = []
    for i in sure.argsort(descending=True).tolist():
        if not kept or overlap(boxes[i][None], boxes[kept]).max() < most:
            kept.append(i)
    return kept


@torch.no_grad()
def find(net: nn.Module, x: torch.Tensor, least: float = 0.5) -> tuple[torch.Tensor, torch.Tensor]:
    """The cars in one street, and how sure the network is about each of them."""
    net.eval()
    boxes, sure = boxes_of(net(x[None])[0], least)
    kept = only_the_best(boxes, sure)
    return boxes[kept], sure[kept]


def check(net: nn.Module, X: torch.Tensor, truth: list[torch.Tensor], least: float = 0.5, enough: float = 0.5) -> tuple[float, float]:
    """The share of the reported boxes that are cars, and the share of the cars that were found. Every car counts only once."""
    hits = reported = cars = 0
    for x, t in zip(X, truth, strict=True):
        boxes, _ = find(net, x, least)
        reported, cars = reported + len(boxes), cars + len(t)
        free = set(range(len(t)))
        for b in boxes:
            o = overlap(b[None], t)[0]
            best = max(free, key=lambda j: o[j].item(), default=None)
            if best is not None and o[best] >= enough:
                hits += 1
                free.remove(best)
    return hits / max(reported, 1), hits / cars
