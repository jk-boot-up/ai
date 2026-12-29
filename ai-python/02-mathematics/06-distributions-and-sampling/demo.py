"""Follows a passenger who wants to know when to leave the house."""

import numpy as np
from waiting import draw, share_within, spread_of_averages, summary, trips


def main() -> None:
    rng = np.random.default_rng(5)
    print("One trip says little")
    print("  five trips, in minutes: " + ", ".join(f"{t:.0f}" for t in trips(5, rng)))

    print("\nTen thousand trips have a shape")
    many = trips(10_000, rng)
    for start in range(24, 37, 2):
        share = float(((many >= start) & (many < start + 2)).mean())
        print(f"  {start} to {start + 2} minutes: {'#' * round(share * 100):<33} {share:.1%}")

    print("\nTwo numbers describe it")
    mean, deviation = summary(many)
    print(f"  the mean is {mean:.1f} minutes, the standard deviation {deviation:.1f}")
    for k in (1, 2, 3):
        print(f"  at most {k} deviation{'s' if k > 1 else ' '} from the mean: {share_within(many, k):.0%} of all trips")

    print("\nWhen to leave the house")
    print(f"  with {mean:.0f} minutes, half of the time too late: {(many > mean).mean():.0%}")
    print(f"  with two deviations more, {mean + 2 * deviation:.0f} minutes, late in {(many > mean + 2 * deviation).mean():.1%} of all trips")

    print("\nHow many people to ask")
    for size in (1, 4, 16, 100):
        print(f"  the average of {size:>3} answers is usually off by {spread_of_averages(size, 20_000, rng):.2f} minutes")

    print("\nDrawing with different chances")
    chances = {"sun": 0.6, "clouds": 0.3, "rain": 0.1}
    for n in (10, 10_000):
        print(f"  {n:>6,} days: {draw(chances, n, rng)}")


if __name__ == "__main__":
    main()
