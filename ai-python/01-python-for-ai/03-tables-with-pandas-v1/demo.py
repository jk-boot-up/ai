"""Follows a small table of weather records with the usual troubles: a gap, a double row and a broken thermometer."""

from weather import averages, drop_doubles, drop_impossible, group_by_month, read_table

TEXT = """month,day,degrees
Jan,1,2
Jan,2,
Jan,3,-4
Jan,4,5
Jul,1,24
Jul,2,28
Jul,2,28
Jul,3,999
Jul,4,26
"""


def shown(value: float | None) -> str:
    return "gap" if value is None else f"{value:g}"


def main() -> None:
    rows = read_table(TEXT)
    print("The table as it arrives")
    for row in rows:
        print(f"  {row.month} {row.day}: {shown(row.degrees)}")

    print("\nThe answer without cleaning")
    for month, value in averages(group_by_month(rows)).items():
        print(f"  {month}: {value:.1f} degrees on average")

    print("\nCleaning, one trouble at a time")
    single = drop_doubles(rows)
    clean = drop_impossible(single)
    print(f"  rows: {len(rows)}, without the double one: {len(single)}")
    print(f"  the 999 becomes a {shown(clean[6].degrees)}, because no day is that hot")
    print(f"  gaps now: {sum(row.degrees is None for row in clean)}, and they stay gaps")

    print("\nSplit, calculate, put together")
    groups = group_by_month(clean)
    for month, values in groups.items():
        print(f"  {month}: {[f'{v:g}' for v in values]} add up to {sum(values):g}, divided by {len(values)}")

    print("\nThe answer after cleaning")
    for month, value in averages(groups).items():
        print(f"  {month}: {value:.1f} degrees on average")

    print("\nWhat a wrong filling does")
    january = [0 if row.degrees is None else row.degrees for row in clean if row.month == "Jan"]
    print(f"  January with the gap as 0:   {sum(january) / len(january):.2f}")
    print(f"  January without the gap:     {sum(groups['Jan']) / len(groups['Jan']):.2f}")


if __name__ == "__main__":
    main()
