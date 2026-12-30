"""A small window slides over a photo, and at every place it asks one question."""

import numpy as np
from sklearn.datasets import load_sample_image

BLUR = np.ones((3, 3)) / 9
UPRIGHT = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)
LYING = UPRIGHT.T
SHARPEN = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=float)


def photo(smaller: int = 8) -> np.ndarray:
    """A photo of a Chinese palace in shades of grey, from 0 (black) to 1 (white), made smaller by averaging little squares."""
    grey = load_sample_image("china.jpg").mean(axis=2) / 255
    h, w = (s // smaller * smaller for s in grey.shape)
    return grey[:h, :w].reshape(h // smaller, smaller, w // smaller, smaller).mean(axis=(1, 3))


def slide(picture: np.ndarray, window: np.ndarray, stride: int = 1, edge: int = 0) -> np.ndarray:
    """Puts the window on every place, multiplies point by point, and adds up. O(places · window)."""
    if edge:
        picture = np.pad(picture, edge)
    h, w = window.shape
    rows, cols = (picture.shape[0] - h) // stride + 1, (picture.shape[1] - w) // stride + 1
    out = np.empty((rows, cols))
    for r in range(rows):
        for c in range(cols):
            place = picture[r * stride : r * stride + h, c * stride : c * stride + w]
            out[r, c] = (place * window).sum()
    return out


def edges(picture: np.ndarray) -> np.ndarray:
    """How strong the edge is at every place, whichever way it runs."""
    return np.hypot(slide(picture, UPRIGHT), slide(picture, LYING))


def strongest(picture: np.ndarray, size: int = 2) -> np.ndarray:
    """Max pooling: of every little square, only the largest number is kept."""
    h, w = (s // size * size for s in picture.shape)
    return picture[:h, :w].reshape(h // size, size, w // size, size).max(axis=(1, 3))


def find(picture: np.ndarray, pattern: np.ndarray) -> tuple[int, int]:
    """Where in the picture is this pattern? A window that looks like the pattern answers loudest there."""
    window = pattern - pattern.mean()
    answer = slide(picture, window)
    # bright places are loud anyway, so each answer is divided by how lively its place is
    ones = np.ones_like(window)
    lively = slide(picture**2, ones) - slide(picture, ones) ** 2 / window.size
    r, c = np.unravel_index(int((answer / np.sqrt(lively + 1e-9)).argmax()), answer.shape)
    return int(r), int(c)
