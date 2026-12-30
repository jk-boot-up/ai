"""How work is shared among many machines, shown on one computer: four workers, and every number that travels between them is counted."""

import numpy as np


def lesson(n: int = 512, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, (n, 16))
    return x, np.sin(x[:, :4].sum(1, keepdims=True)) + x[:, 4:5]


def start(sizes: tuple[int, ...] = (16, 64, 64, 1), seed: int = 0) -> list[np.ndarray]:
    rng = np.random.default_rng(seed)
    return [rng.normal(0, 1 / np.sqrt(a), (a, b)) for a, b in zip(sizes[:-1], sizes[1:], strict=True)]


def forward(w: list[np.ndarray], x: np.ndarray) -> list[np.ndarray]:
    out = [x]
    for i, m in enumerate(w):
        x = out[-1] @ m
        out.append(np.maximum(0, x) if i < len(w) - 1 else x)
    return out


def backward(w: list[np.ndarray], steps: list[np.ndarray], off: np.ndarray) -> list[np.ndarray]:
    grads = [None] * len(w)
    for i in reversed(range(len(w))):
        grads[i] = steps[i].T @ off
        if i:
            off = (off @ w[i].T) * (steps[i] > 0)
    return grads


def alone(w: list[np.ndarray], x: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
    """One machine does everything."""
    s = forward(w, x)
    return backward(w, s, (s[-1] - y) / len(x))


class Wire:
    """Counts what travels between the workers."""

    def __init__(self) -> None:
        self.numbers, self.busiest = 0, {}

    def send(self, who: int, much: np.ndarray) -> np.ndarray:
        self.numbers += much.size
        self.busiest[who] = self.busiest.get(who, 0) + much.size
        return much.copy()


def through_a_boss(parts: list[np.ndarray], wire: Wire) -> list[np.ndarray]:
    """Everybody sends everything to the first one, who adds it up, and sends it back to everybody."""
    total = parts[0] + sum(wire.send(0, p) for p in parts[1:])
    return [total] + [wire.send(0, total) for _ in parts[1:]]


def in_a_ring(parts: list[np.ndarray], wire: Wire) -> list[np.ndarray]:
    """Everybody sits in a circle, and only ever passes one piece on to the neighbour. First the pieces are added up, and then handed round."""
    n = len(parts)
    pieces = [np.array_split(p.ravel().copy(), n) for p in parts]
    for t in range(n - 1):
        moving = [(i, (i - t) % n, wire.send(i, pieces[i][(i - t) % n])) for i in range(n)]
        for i, k, p in moving:
            pieces[(i + 1) % n][k] += p
    for t in range(n - 1):
        moving = [(i, (i + 1 - t) % n, wire.send(i, pieces[i][(i + 1 - t) % n])) for i in range(n)]
        for i, k, p in moving:
            pieces[(i + 1) % n][k] = p
    return [np.concatenate(p).reshape(parts[0].shape) for p in pieces]


def share_the_examples(w: list[np.ndarray], x: np.ndarray, y: np.ndarray, workers: int, way=in_a_ring) -> tuple[list[np.ndarray], Wire]:
    """Everybody has the whole model, but only a part of the examples. In the end, all of them get the same average."""
    wire = Wire()
    each = [alone(w, a, b) for a, b in zip(np.array_split(x, workers), np.array_split(y, workers), strict=True)]
    done = [way([g[i] for g in each], wire) for i in range(len(w))]
    assert all(np.allclose(d[0], other) for d in done for other in d)              # nobody has a different result
    return [d[0] / workers for d in done], wire


def share_the_layers(w: list[np.ndarray], x: np.ndarray, y: np.ndarray) -> tuple[list[np.ndarray], Wire]:
    """Each worker has only one layer, as on an assembly line. What travels is not the weights, but the half-finished work."""
    wire, s = Wire(), [x]
    for i, m in enumerate(w):
        z = s[-1] @ m
        s.append(np.maximum(0, z) if i < len(w) - 1 else z)
        if i < len(w) - 1:
            wire.send(i, s[-1])
    off, grads = (s[-1] - y) / len(x), [None] * len(w)
    for i in reversed(range(len(w))):
        grads[i] = s[i].T @ off
        if i:
            off = wire.send(i, (off @ w[i].T) * (s[i] > 0))
    return grads, wire


def seconds(workers: int, work: float = 1.0, weights: float = 1e9, line: float = 10e9) -> float:
    """How long one step takes: the work gets shorter with every worker, and the ring hardly does. `line` is how many numbers it carries in a second."""
    return work / workers + 2 * weights * (workers - 1) / workers / line
