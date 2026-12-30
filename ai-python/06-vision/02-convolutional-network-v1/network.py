"""A convolutional network by hand: windows that are learned, the strongest answers, and then a decision."""

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from sklearn.datasets import load_digits


def moved_digits(size: int = 14, seed: int = 0) -> tuple[np.ndarray, ...]:
    """Handwritten digits, each at a random place on a larger sheet. 1,297 to learn from, 500 for the exam."""
    X, y = load_digits(return_X_y=True)
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(y))
    sheet = np.zeros((len(y), size, size))
    for i, (r, c) in enumerate(rng.integers(0, size - 7, (len(y), 2))):
        sheet[i, r : r + 8, c : c + 8] = X[order[i]].reshape(8, 8) / 16
    y = y[order]
    return sheet[:-500], y[:-500], sheet[-500:], y[-500:]


class Windows:
    """Many small windows. The same few weights are used at every place."""

    def __init__(self, inputs: int, windows: int, size: int, rng: np.random.Generator) -> None:
        self.W = rng.normal(0, np.sqrt(2 / (inputs * size * size)), (windows, inputs, size, size))
        self.b = np.zeros(windows)
        self.size = size

    def forward(self, x: np.ndarray) -> np.ndarray:
        """x: examples, inputs, rows, columns."""
        self.shape = x.shape
        self.places = sliding_window_view(x, (self.size, self.size), axis=(2, 3))
        return np.einsum("nirchw,kihw->nkrc", self.places, self.W, optimize=True) + self.b[:, None, None]

    def backward(self, blame: np.ndarray) -> np.ndarray:
        """Every place where a window was used adds to its slopes, and gets its share of the blame."""
        self.dW = np.einsum("nirchw,nkrc->kihw", self.places, blame, optimize=True)
        self.db = blame.sum(axis=(0, 2, 3))
        back = np.zeros(self.shape)
        rows, cols = blame.shape[2:]
        for h in range(self.size):
            for w in range(self.size):
                back[:, :, h : h + rows, w : w + cols] += np.einsum("nkrc,ki->nirc", blame, self.W[:, :, h, w], optimize=True)
        return back


class Strongest:
    """Of each little square, only the largest number goes on, and only it gets the blame."""

    def forward(self, x: np.ndarray) -> np.ndarray:
        n, k, h, w = x.shape
        self.shape = x.shape
        squares = x[:, :, : h // 2 * 2, : w // 2 * 2].reshape(n, k, h // 2, 2, w // 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(n, k, h // 2, w // 2, 4)
        self.which = squares.argmax(axis=4)
        return squares.max(axis=4)

    def backward(self, blame: np.ndarray) -> np.ndarray:
        n, k, h, w = blame.shape
        squares = (np.arange(4) == self.which[..., None]) * blame[..., None]
        back = np.zeros(self.shape)
        back[:, :, : h * 2, : w * 2] = squares.reshape(n, k, h, w, 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(n, k, h * 2, w * 2)
        return back


class Bend:
    def forward(self, x: np.ndarray) -> np.ndarray:
        self.on = x > 0
        return x * self.on

    def backward(self, blame: np.ndarray) -> np.ndarray:
        return blame * self.on


class Full:
    """The ordinary layer: everything with everything."""

    def __init__(self, inputs: int, outputs: int, rng: np.random.Generator) -> None:
        self.W, self.b = rng.normal(0, np.sqrt(2 / inputs), (inputs, outputs)), np.zeros(outputs)

    def forward(self, x: np.ndarray) -> np.ndarray:
        self.shape, self.x = x.shape, x.reshape(len(x), -1)
        return self.x @ self.W + self.b

    def backward(self, blame: np.ndarray) -> np.ndarray:
        self.dW, self.db = self.x.T @ blame, blame.sum(axis=0)
        return (blame @ self.W.T).reshape(self.shape)


class Net:
    def __init__(self, layers: list) -> None:
        self.layers = layers
        self.speed = {}

    def weights(self) -> int:
        return sum(la.W.size + la.b.size for la in self.layers if hasattr(la, "W"))

    def forward(self, x: np.ndarray) -> np.ndarray:
        x = x[:, None]
        for la in self.layers:
            x = la.forward(x)
        e = np.exp(x - x.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)

    def backward(self, x: np.ndarray, y: np.ndarray) -> float:
        p = self.forward(x)
        blame = (p - np.eye(10)[y]) / len(y)
        for la in reversed(self.layers):
            blame = la.backward(blame)
        return float(-np.log(p[np.arange(len(y)), y] + 1e-12).mean())

    def fit(self, X: np.ndarray, y: np.ndarray, rounds: int = 20, rate: float = 0.05, seed: int = 0) -> list[float]:
        """Handfuls of 32, and steps like a rolling ball."""
        rng, history = np.random.default_rng(seed), []
        for _ in range(rounds):
            total = []
            for part in np.array_split(rng.permutation(len(y)), len(y) // 32):
                total.append(self.backward(X[part], y[part]))
                for i, la in enumerate(self.layers):
                    for name in ("W", "b") if hasattr(la, "W") else ():
                        self.speed[i, name] = 0.9 * self.speed.get((i, name), 0) + getattr(la, "d" + name)
                        setattr(la, name, getattr(la, name) - rate * self.speed[i, name])
            history.append(float(np.mean(total)))
        return history

    def right(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean(self.forward(X).argmax(axis=1) == y))


def with_windows(size: int = 14, seed: int = 0) -> Net:
    rng = np.random.default_rng(seed)
    after = ((size - 2) // 2 - 2) // 2
    return Net([Windows(1, 16, 3, rng), Bend(), Strongest(), Windows(16, 32, 3, rng), Bend(), Strongest(), Full(32 * after * after, 10, rng)])


def without_windows(size: int = 14, hidden: int = 64, seed: int = 0) -> Net:
    rng = np.random.default_rng(seed)
    return Net([Full(size * size, hidden, rng), Bend(), Full(hidden, 10, rng)])
