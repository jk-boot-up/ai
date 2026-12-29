"""Draws charts of the weather, and works out how honest a bar chart is."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")                      # draws into a file, needs no window
import matplotlib.pyplot as plt  # noqa: E402


def bar_heights(values: list[float], axis_start: float) -> list[float]:
    """How long each bar looks when the axis begins at axis_start."""
    return [value - axis_start for value in values]


def exaggeration(small: float, large: float, axis_start: float) -> float:
    """How many times larger the difference looks than it is. 1 is honest: that is the case for an axis from zero."""
    low, high = bar_heights([small, large], axis_start)
    if low <= 0:
        return float("inf")
    return (high / low) / (large / small)


def histogram(values: list[float], start: float, width: float, count: int) -> list[int]:
    """How many values fall into each box. A value on a border belongs to the box above it; others outside are not counted."""
    boxes = [0] * count
    for value in values:
        box = int((value - start) // width)
        if 0 <= box < count:
            boxes[box] += 1
    return boxes


def save_line(months: list[str], degrees: list[float], path: Path) -> None:
    """A line for something that changes over time, with a title, names for both axes and the unit."""
    figure, axes = plt.subplots(figsize=(7, 4))
    axes.plot(months, degrees, marker="o")
    axes.set(title="Warm summers, cold winters", xlabel="month", ylabel="average temperature in degrees Celsius")
    axes.axhline(0, linewidth=0.8, color="grey")
    figure.tight_layout()
    figure.savefig(path)
    plt.close(figure)


def save_bars(names: list[str], values: list[float], axis_start: float, path: Path) -> None:
    """Bars to compare a few things. With an axis_start above zero, the picture misleads."""
    figure, axes = plt.subplots(figsize=(5, 4))
    axes.bar(names, values)
    axes.set_ylim(axis_start, max(values) * 1.02)
    axes.set(title="Rainy days in a year", ylabel="days")
    figure.tight_layout()
    figure.savefig(path)
    plt.close(figure)
