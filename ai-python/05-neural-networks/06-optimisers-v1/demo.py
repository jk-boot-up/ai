"""Follows four hikers who go down the same valley in the fog, each in their own way."""

import numpy as np
from downhill import Adam, Ball, OwnSteps, Plain, steps_needed, valley, valley_slope, walk

START = (-9.0, 1.0)


def hikers() -> dict:
    return {"plain steps": Plain(0.035), "a rolling ball": Ball(0.02), "own step sizes": OwnSteps(0.1), "Adam": Adam(0.3)}


def noisy(seed: int, size: float):
    """The slope as a hiker feels it who only asks a few people for the way."""
    rng = np.random.default_rng(seed)
    return lambda w: valley_slope(w) + rng.normal(0, size, 2) * np.array([1, 7])


def main() -> None:
    print("A long and narrow valley")
    print(f"  the start is {valley(np.array(START)):.1f} high; it is fifty times steeper across than along")

    print("\nThe size of a plain step")
    for rate in (0.001, 0.035, 0.041):
        path = walk(Plain(rate), valley_slope, START, 200)
        end = valley(path[-1])
        print(f"  {rate:<5}: after 200 steps {'far up on the other side, it flew out' if end > 1000 else f'{end:.4f} high'}")

    print("\nFour hikers")
    for name, way in hikers().items():
        path = walk(way, valley_slope, START, 1000)
        need = steps_needed(path, valley)
        print(f"  {name:<15} after 20 steps {valley(path[20]):>7.3f} high, " + (f"at the bottom after {need} steps" if need else "never quite at the bottom"))

    print("\nThe first step")
    slope = valley_slope(np.array(START))
    print(f"  the slope is {slope[0]:.0f} along and {slope[1]:.0f} across")
    for name in ("plain steps", "Adam"):
        move = hikers()[name].step(np.array(START), slope) - START
        print(f"  {name:<12} moves by {move[0]:+.2f} along and {move[1]:+.2f} across")

    print("\nIn the fog")
    for name, rate in (("large steps", 0.03), ("small steps", 0.003)):
        path = walk(Plain(rate), noisy(0, 3), START, 2000)
        print(f"  {name} all the time: {np.mean([valley(w) for w in path[-300:]]):.3f} high at the end")
    w, feel = np.array(START), noisy(0, 3)
    heights = []
    for i in range(2000):
        w = Plain(0.03 * 0.5 * (1 + np.cos(np.pi * i / 2000))).step(w, feel(w))
        heights.append(valley(w))
    print(f"  smaller and smaller steps: {np.mean(heights[-300:]):.3f} high at the end")


if __name__ == "__main__":
    main()
