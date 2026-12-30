"""Backpropagation: send the numbers forwards, then send the blame backwards, layer by layer."""

import numpy as np


def forward(params: list[np.ndarray], X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """One hidden layer with tanh, and one answer between 0 and 1. Returns the hidden numbers and the answers."""
    W1, b1, W2, b2 = params
    H = np.tanh(X @ W1 + b1)
    return H, 1 / (1 + np.exp(-(H @ W2 + b2)))


def loss(params: list[np.ndarray], X: np.ndarray, y: np.ndarray) -> float:
    """How surprised the network is by the truth (cross-entropy)."""
    p = forward(params, X)[1]
    return float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12)))


def backward(params: list[np.ndarray], X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
    """The slope for every weight, in one walk back. It costs about as much as two walks forwards."""
    W1, b1, W2, b2 = params
    H, p = forward(params, X)
    blame_out = (p - y) / len(X)                        # how much each answer was too high
    blame_hidden = (blame_out @ W2.T) * (1 - H**2)      # each hidden neuron gets blame along its weights
    return [X.T @ blame_hidden, blame_hidden.sum(axis=0), H.T @ blame_out, blame_out.sum(axis=0)]


def by_trying(params: list[np.ndarray], X: np.ndarray, y: np.ndarray, tiny: float = 1e-5) -> list[np.ndarray]:
    """The same slopes, but by moving each weight a tiny bit and looking. Two walks forwards for every single weight."""
    slopes = [np.zeros_like(p) for p in params]
    for p, s in zip(params, slopes, strict=True):
        for i in np.ndindex(p.shape):
            old = p[i]
            p[i] = old + tiny
            up = loss(params, X, y)
            p[i] = old - tiny
            s[i] = (up - loss(params, X, y)) / (2 * tiny)
            p[i] = old
    return slopes


def start(inputs: int, hidden: int, seed: int = 0) -> list[np.ndarray]:
    rng = np.random.default_rng(seed)
    return [rng.normal(0, 1, (inputs, hidden)), np.zeros(hidden), rng.normal(0, 1, (hidden, 1)), np.zeros(1)]


def learn(params: list[np.ndarray], X: np.ndarray, y: np.ndarray, rounds: int, rate: float = 0.5) -> list[float]:
    """Walks downhill with all weights at once. Changes `params` and returns the loss after each round."""
    history = []
    for _ in range(rounds):
        for p, s in zip(params, backward(params, X, y), strict=True):
            p -= rate * s
        history.append(loss(params, X, y))
    return history
