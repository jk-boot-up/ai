"""What happens to a signal on its way through many layers, forwards and backwards, with different bends and starting values."""

import numpy as np

BENDS = {
    "sigmoid": (lambda z: 1 / (1 + np.exp(-z)), lambda z, a: a * (1 - a)),
    "tanh": (np.tanh, lambda z, a: 1 - a**2),
    "relu": (lambda z: np.maximum(z, 0), lambda z, a: (z > 0).astype(float)),
}


def good_size(bend: str, inputs: int) -> float:
    """How large the starting weights should be, so that a signal keeps its strength: Xavier for tanh and sigmoid, He for relu."""
    return float(np.sqrt((2 if bend == "relu" else 1) / inputs))


def journey(bend: str, size: float, layers: int = 20, width: int = 200, seed: int = 0) -> tuple[list[float], list[float]]:
    """Sends 100 random examples through the layers and a slope back. Returns the strength after each layer, both ways."""
    f, slope = BENDS[bend]
    rng = np.random.default_rng(seed)
    a = rng.normal(0, 1, (100, width))
    weights, seen, forwards = [], [], []
    for _ in range(layers):
        W = rng.normal(0, size, (width, width))
        z = a @ W
        a = f(z)
        weights.append(W)
        seen.append((z, a))
        forwards.append(float(a.std()))
    back = rng.normal(0, 1, a.shape)
    backwards = []
    for W, (z, a) in zip(reversed(weights), reversed(seen), strict=True):
        back = (back * slope(z, a)) @ W.T
        backwards.append(float(back.std()))
    return forwards, backwards[::-1]


def learn(bend: str, size: float | None, X: np.ndarray, y: np.ndarray, rounds: int = 300, rate: float = 0.1, seed: int = 0) -> list[float]:
    """A network with six hidden layers of 24 neurons learns yes or no. `size` None means good starting values. Returns the loss after each round."""
    f, slope = BENDS[bend]
    rng = np.random.default_rng(seed)
    sizes = [X.shape[1], *[24] * 6, 1]
    W = [rng.normal(0, good_size(bend, a) if size is None else size, (a, b)) for a, b in zip(sizes, sizes[1:], strict=False)]
    b = [np.zeros(s) for s in sizes[1:]]
    history = []
    for _ in range(rounds):
        inputs, zs = [X], []
        for i in range(len(W)):
            zs.append(inputs[-1] @ W[i] + b[i])
            inputs.append(f(zs[-1]) if i < len(W) - 1 else 1 / (1 + np.exp(-np.clip(zs[-1], -500, 500))))
        p = inputs[-1]
        history.append(float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12))))
        blame = (p - y) / len(X)
        for i in reversed(range(len(W))):
            down, side = inputs[i].T @ blame, blame.sum(axis=0)
            if i:
                blame = (blame @ W[i].T) * slope(zs[i - 1], inputs[i])
            W[i] -= rate * down
            b[i] -= rate * side
    return history
