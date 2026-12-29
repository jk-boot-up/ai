"""Follows one year of weather through the charts that explain it, and through one that misleads."""

import tempfile
from pathlib import Path

from charts import bar_heights, exaggeration, histogram, save_bars, save_line

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DEGREES = [-1, 1, 5, 9, 14, 18, 21, 20, 16, 10, 5, 1]
RAINY = {"Northtown": 150, "Southtown": 156}
JULY = [15, 17, 18, 19, 19, 20, 20, 20, 21, 21, 21, 21, 22, 22, 23, 24, 26, 33]


def main() -> None:
    print("Twelve numbers in a row")
    print("  " + "  ".join(f"{m} {d}" for m, d in zip(MONTHS, DEGREES, strict=True)))

    print("\nA line for something that changes")
    for month, value in zip(MONTHS[:7], DEGREES, strict=False):
        print(f"  {month} {' ' * (value + 1)}*  {value}")
    print("  the line climbs until July, and falls again after it")

    print("\nBars to compare a few things")
    for name, days in RAINY.items():
        print(f"  {name}: {'#' * (days // 5)} {days} rainy days")
    print(f"  the difference is {RAINY['Southtown'] - RAINY['Northtown']} days, or {RAINY['Southtown'] / RAINY['Northtown'] - 1:.0%}")

    print("\nThe same bars, made to mislead")
    for start in (0, 100, 145):
        low, high = bar_heights(list(RAINY.values()), start)
        print(f"  axis from {start:>3}: bars of {low:>3} and {high:>3}, so one looks {high / low:.2f} times as long")
    print(f"  the difference is blown up {exaggeration(150, 156, 145):.1f} times")

    print("\nA histogram for many values of one kind")
    for i, count in enumerate(histogram(JULY, 14, 4, 5)):
        print(f"  {14 + 4 * i} to {17 + 4 * i} degrees: {'#' * count} {count}")
    print(f"  the average is {sum(JULY) / len(JULY):.1f}, but it does not tell of the one day with {max(JULY)}")

    print("\nReal charts, as files")
    with tempfile.TemporaryDirectory() as folder:
        line, bars = Path(folder) / "year.png", Path(folder) / "rain.png"
        save_line(MONTHS, DEGREES, line)
        save_bars(list(RAINY), list(RAINY.values()), 0, bars)
        print(f"  two pictures were drawn: {[p.name for p in (line, bars) if p.stat().st_size > 5000]}")
    print("  each has a title that says the message, names on the axes, and the unit")


if __name__ == "__main__":
    main()
