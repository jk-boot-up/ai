"""Curves that bend too much, and a price for large numbers that keeps them calm."""

import numpy as np


def powers(x: np.ndarray, degree: int) -> np.ndarray:
    """One row for each point: 1, x, x squared, and so on. More columns allow more bends."""
    return np.column_stack([x**k for k in range(degree + 1)])


def solve(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Solves A w = b by elimination, always with the largest pivot. O(k^3) for k unknowns."""
    M = np.column_stack([A, b]).astype(float)
    k = len(M)
    for i in range(k):
        best = i + int(np.argmax(np.abs(M[i:, i])))
        M[[i, best]] = M[[best, i]]
        for j in range(i + 1, k):
            M[j, i:] -= M[j, i] / M[i, i] * M[i, i:]
    w = np.zeros(k)
    for i in reversed(range(k)):
        w[i] = (M[i, -1] - M[i, i + 1:k] @ w[i + 1:]) / M[i, i]
    return w


def fit(x: np.ndarray, y: np.ndarray, degree: int, calm: float = 0.0) -> np.ndarray:
    """The numbers of the best curve. `calm` is the price for large numbers (ridge regression); the first number is free."""
    X = powers(x, degree)
    price = calm * np.eye(degree + 1)
    price[0, 0] = 0
    return solve(X.T @ X + price, X.T @ y)


def predict(w: np.ndarray, x: np.ndarray) -> np.ndarray:
    return powers(x, len(w) - 1) @ w


def mistake(w: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    """The root of the mean squared mistake, in the unit of y."""
    return float(np.sqrt(((predict(w, x) - y) ** 2).mean()))


def best_calm(x: np.ndarray, y: np.ndarray, x_check: np.ndarray, y_check: np.ndarray, degree: int, candidates: list[float]) -> float:
    """Chooses the price with points that were not used for learning."""
    return min(candidates, key=lambda c: mistake(fit(x, y, degree, c), x_check, y_check))
