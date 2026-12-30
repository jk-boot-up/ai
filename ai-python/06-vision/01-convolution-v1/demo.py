"""Follows a small window that slides over the photo of a palace."""

import numpy as np
from window import BLUR, LYING, UPRIGHT, edges, find, photo, slide, strongest


def main() -> None:
    p = photo()
    print("A photo is a table")
    print(f"  {p.shape[0]} rows, {p.shape[1]} columns; the darkest point is {p.min():.2f}, the brightest {p.max():.2f}")

    print("\nOne place of the window")
    wall = np.array([[0, 0, 1, 1, 1]] * 4, dtype=float)
    place = wall[:3, :3]
    print(f"  dark on the left, bright on the right: {(place * UPRIGHT).sum():.0f}")
    print(f"  bright everywhere: {(np.ones((3, 3)) * UPRIGHT).sum():.0f}")

    print("\nSlide over the wall")
    for row in slide(wall, UPRIGHT):
        print("  " + " ".join(f"{v:.0f}" for v in row))

    print("\nDifferent windows, different questions")
    noisy = p + np.random.default_rng(0).normal(0, 0.1, p.shape)
    clean = p[1:-1, 1:-1]
    print(f"  the average window: noise {np.abs(noisy[1:-1, 1:-1] - clean).mean():.3f} becomes {np.abs(slide(noisy, BLUR) - clean).mean():.3f}")
    print(f"  upright edges {np.abs(slide(p, UPRIGHT)).mean():.2f}, lying edges {np.abs(slide(p, LYING)).mean():.2f} on average")
    e = edges(p)
    print(f"  in the sky (top five rows) {e[:5].mean():.2f}, in the palace below {e[5:].mean():.2f}")

    print("\nBorders and steps")
    window = np.ones((3, 3))
    print(f"  photo {p.shape}, after the window {slide(p, window).shape}")
    print(f"  with a border of zeros {slide(p, window, edge=1).shape}, in steps of two {slide(p, window, stride=2, edge=1).shape}")

    print("\nKeep only the strongest")
    print(f"  {e.shape} becomes {strongest(e).shape}, and again {strongest(strongest(e)).shape}")

    print("\nFind a piece of the photo")
    r, c = find(noisy, p[30:38, 40:48])
    print(f"  cut out at row 30, column 40; found in the noisy photo at row {r}, column {c}")


if __name__ == "__main__":
    main()
