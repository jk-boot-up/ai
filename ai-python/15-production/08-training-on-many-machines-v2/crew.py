"""Real programs side by side, and a library that does the talking for them: training with several processes on one computer."""

import os
import socket
import sys
from datetime import timedelta
from pathlib import Path

import torch
import torch.distributed as dist
from torch import nn
from torch.multiprocessing.spawn import start_processes
from torch.nn.parallel import DistributedDataParallel


def lesson(n: int = 512) -> tuple[torch.Tensor, torch.Tensor]:
    g = torch.Generator().manual_seed(0)
    x = torch.randn(n, 16, generator=g)
    return x, torch.sin(x[:, :4].sum(1, keepdim=True)) + x[:, 4:5]


def network() -> nn.Module:
    torch.manual_seed(0)
    return nn.Sequential(nn.Linear(16, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 1))


def off(net: nn.Module) -> float:
    with torch.no_grad():
        x, y = lesson()
        return float(((net(x) - y) ** 2).mean())


def alone(rounds: int = 60) -> nn.Module:
    """One program does everything."""
    torch.set_num_threads(1)
    net = network()
    step, (x, y) = torch.optim.SGD(net.parameters(), lr=0.05), lesson()
    for _ in range(rounds):
        step.zero_grad()
        ((net(x) - y) ** 2).mean().backward()
        step.step()
    return net


def free_door() -> int:
    """A number for the meeting point, which nobody else is using at the moment."""
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def join(me: int, crew: int, door: int) -> None:
    """Everybody goes to the meeting point, says their number, and waits until all of them are there."""
    os.environ |= {"MASTER_ADDR": "127.0.0.1", "MASTER_PORT": str(door), "GLOO_SOCKET_IFNAME": "lo0" if sys.platform == "darwin" else "lo"}
    torch.set_num_threads(1)
    dist.init_process_group("gloo", rank=me, world_size=crew, timeout=timedelta(seconds=15))


def count_off(me: int, crew: int, door: int, folder: str) -> None:
    """The smallest example: everybody brings a number, and in the end, everybody knows the sum."""
    join(me, crew, door)
    t = torch.tensor([10.0 * (me + 1)])
    brought = t.item()
    dist.all_reduce(t)
    Path(folder, f"count{me}").write_text(f"{brought:.0f} {t.item():.0f}")
    dist.destroy_process_group()


def train(me: int, crew: int, door: int, folder: str, rounds: int, falls_at: int | None) -> None:
    """Each program has the whole model, and its own part of the examples. The library adds up what they have learned, after each round."""
    join(me, crew, door)
    x, y = lesson()
    x, y = x[me::crew], y[me::crew]  # like dealing cards: one for you, one for me
    plain, file = network(), Path(folder, "saved.pt")
    begin = 0
    if file.exists():
        state = torch.load(file, weights_only=True)
        plain.load_state_dict(state["net"])
        begin = state["round"]
    net = DistributedDataParallel(plain)
    step = torch.optim.SGD(net.parameters(), lr=0.05)
    for r in range(begin, rounds):
        if me == 1 and r == falls_at:
            os._exit(1)  # this program simply disappears, without saying goodbye
        step.zero_grad()
        ((net(x) - y) ** 2).mean().backward()  # here, the library talks to the others
        step.step()
        if me == 0 and (r + 1) % 20 == 0:
            torch.save({"net": plain.state_dict(), "round": r + 1}, file)
    torch.save(plain.state_dict(), Path(folder, f"net{me}.pt"))
    Path(folder, f"began{me}").write_text(str(begin))
    dist.destroy_process_group()


def start(work, crew: int, *more) -> bool:
    """Starts the programs, and waits for them. Did all of them get through?"""
    try:
        start_processes(work, (crew, free_door(), *more), nprocs=crew, start_method="spawn")
        return True
    except Exception:
        return False


def result(folder: str, me: int = 0) -> nn.Module:
    net = network()
    net.load_state_dict(torch.load(Path(folder, f"net{me}.pt"), weights_only=True))
    return net


def apart(a: nn.Module, b: nn.Module) -> float:
    """The largest difference between two networks, over all their weights."""
    return max(float((p - q).detach().abs().max()) for p, q in zip(a.parameters(), b.parameters(), strict=True))
