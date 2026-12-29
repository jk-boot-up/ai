"""Follows one tiny photo: read as numbers, made brighter, cropped, and asked questions."""

import time

import numpy as np
from photo import bright_dots, brighter, brighter_with_loops, crop, even_out, small_photo


def show(photo: np.ndarray) -> None:
    for row in photo:
        print("  " + " ".join(f"{v:>3}" for v in row))


def main() -> None:
    photo = small_photo()
    print("A photo is a grid of numbers")
    show(photo)
    print(f"  shape: {photo.shape[0]} rows and {photo.shape[1]} columns, so {photo.size} numbers")

    print("\nBrighter, all at once")
    show(brighter(photo, 60))
    print(f"  the window had 200, and 200 + 60 is 260, but white is 255: {brighter(photo, 60)[1, 2]}")

    print("\nCutting out the window")
    window = crop(photo, 1, 3, 2, 5)
    show(window)
    print(f"  shape: {window.shape[0]} rows and {window.shape[1]} columns")
    print(f"  the cut shares its numbers with the photo: {np.shares_memory(photo, window)}")

    print("\nA question for every dot")
    bright = bright_dots(photo, 100)
    show(bright.astype(int))
    print(f"  bright dots: {bright.sum()} of {photo.size}, or {bright.mean():.0%}")

    print("\nOne answer for each row")
    print(f"  the average of each row:    {[float(v) for v in photo.mean(axis=1)]}")
    print(f"  the average of each column: {[float(v) for v in photo.mean(axis=0)]}")
    print(f"  the second row, from 0 to 1: {[float(v) for v in even_out(photo)[1]]}")

    print("\nWhy not a loop")
    big = np.random.default_rng(1).integers(0, 256, (600, 800))
    start = time.perf_counter()
    slow = brighter_with_loops(big, 60)
    middle = time.perf_counter()
    fast = brighter(big, 60)
    end = time.perf_counter()
    print(f"  a photo with {big.size:,} dots, the same result: {np.array_equal(slow, fast)}")
    print(f"  all at once is more than ten times as fast: {(middle - start) > 10 * (end - middle)}")
    print(f"  one dot takes 1 byte as a small number, and 8 bytes as a large one: {big.astype(np.uint8).nbytes:,} or {big.nbytes:,} bytes")


if __name__ == "__main__":
    main()
