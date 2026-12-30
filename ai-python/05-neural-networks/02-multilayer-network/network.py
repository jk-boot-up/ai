"""A network of layers: every layer weighs the numbers of the one before, and bends them. Only forwards, nothing is learned yet."""

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


def step(z: np.ndarray) -> np.ndarray:
    """Yes or no: 1 above zero, otherwise 0."""
    return (z > 0).astype(float)


def relu(z: np.ndarray) -> np.ndarray:
    """Lets positive numbers through and stops the others."""
    return np.maximum(z, 0)


def same(z: np.ndarray) -> np.ndarray:
    """Does not bend anything."""
    return z


@dataclass
class Layer:
    """Several neurons side by side. Each column of `weights` belongs to one neuron."""

    weights: np.ndarray
    bias: np.ndarray
    bend: Callable[[np.ndarray], np.ndarray] = relu

    def __call__(self, x: np.ndarray) -> np.ndarray:
        """O(inputs * neurons) for each example, all in one multiplication of matrices."""
        return self.bend(x @ self.weights + self.bias)


@dataclass
class Network:
    layers: list[Layer]

    def __call__(self, x: np.ndarray) -> np.ndarray:
        for layer in self.layers:
            x = layer(x)
        return x

    @property
    def size(self) -> int:
        """How many numbers could be learned."""
        return sum(layer.weights.size + layer.bias.size for layer in self.layers)


def one_but_not_both() -> Network:
    """Three neurons, set by hand. The first asks: at least one? The other one: both? The last one: the first, but not the other?"""
    hidden = Layer(np.array([[1.0, 1.0], [1.0, 1.0]]), np.array([-0.5, -1.5]), step)
    return Network([hidden, Layer(np.array([[1.0], [-2.0]]), np.array([-0.5]), step)])


def bumps(places: np.ndarray, heights: np.ndarray, sharp: float = 200.0) -> Network:
    """Builds a curve out of steps: two neurons that bend make one step up at each place."""
    n = len(places)
    weights = np.full((1, 2 * n), sharp)
    bias = np.concatenate([-sharp * places, -sharp * places - 1])
    out = np.concatenate([heights, -heights])[:, None]
    return Network([Layer(weights, bias, relu), Layer(out, np.zeros(1), same)])


def imitate(curve: Callable[[np.ndarray], np.ndarray], steps: int) -> Network:
    """A network that follows a curve between 0 and 1 with a staircase of so many steps."""
    places = np.arange(steps) / steps
    values = curve(places + 0.5 / steps)
    return bumps(places - 1e-9, np.diff(values, prepend=0.0))


def random_network(sizes: list[int], bend: Callable[[np.ndarray], np.ndarray], seed: int = 0) -> Network:
    rng = np.random.default_rng(seed)
    pairs = list(zip(sizes, sizes[1:], strict=False))
    return Network([Layer(rng.normal(0, 1, p), rng.normal(0, 1, p[1]), bend if i < len(pairs) - 1 else same) for i, p in enumerate(pairs)])
