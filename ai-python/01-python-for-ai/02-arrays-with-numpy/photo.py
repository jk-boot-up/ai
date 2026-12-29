"""A black and white photo as a grid of numbers, and what can be done to it without a loop."""

import numpy as np

Photo = np.ndarray          # rows and columns of whole numbers from 0 (black) to 255 (white)


def small_photo() -> Photo:
    """A photo of 4 by 6 dots: a dark sky, and a bright window in the middle."""
    photo = np.full((4, 6), 40)
    photo[1:3, 2:5] = 200
    return photo


def brighter_with_loops(photo: Photo, more: int) -> Photo:
    """Adds the same amount to every dot, one dot after another."""
    out = photo.copy()
    for row in range(photo.shape[0]):
        for column in range(photo.shape[1]):
            out[row, column] = min(max(int(photo[row, column]) + more, 0), 255)
    return out


def brighter(photo: Photo, more: int) -> Photo:
    """The same in one go: the sum is made for all dots, and kept between black and white."""
    return np.clip(photo.astype(int) + more, 0, 255)


def crop(photo: Photo, top: int, bottom: int, left: int, right: int) -> Photo:
    """The rows from top up to, but without, bottom, and the same for the columns. It is a view: no dot is copied."""
    return photo[top:bottom, left:right]


def bright_dots(photo: Photo, limit: int) -> np.ndarray:
    """True for each dot that is brighter than the limit."""
    return photo > limit


def even_out(photo: Photo) -> np.ndarray:
    """Stretches each row so that its darkest dot becomes 0 and its brightest 1. A row of one shade becomes 0."""
    low = photo.min(axis=1, keepdims=True)
    spread = photo.max(axis=1, keepdims=True) - low
    return (photo - low) / np.where(spread == 0, 1, spread)
