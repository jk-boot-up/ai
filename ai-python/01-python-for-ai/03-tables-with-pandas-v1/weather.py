"""A table of weather records without any library: read it, clean it, group it by month."""

from dataclasses import dataclass

GAP = None


@dataclass(frozen=True)
class Day:
    """One row of the table. The temperature is None where the thermometer did not work."""

    month: str
    day: int
    degrees: float | None


def read_table(text: str) -> list[Day]:
    """Reads lines such as "Jan,3,-2.5". An empty last field is a gap in the data."""
    rows = []
    for line in text.strip().split("\n")[1:]:
        month, day, degrees = line.split(",")
        rows.append(Day(month, int(day), float(degrees) if degrees else GAP))
    return rows


def drop_doubles(rows: list[Day]) -> list[Day]:
    """Keeps the first of all rows that are exactly the same. O(n) time, with a set of the rows already seen."""
    seen: set[Day] = set()
    return [row for row in rows if not (row in seen or seen.add(row))]


def drop_impossible(rows: list[Day], low: float = -60, high: float = 60) -> list[Day]:
    """Turns temperatures that cannot be true into gaps. The day itself stays in the table."""
    return [row if row.degrees is None or low <= row.degrees <= high else Day(row.month, row.day, GAP) for row in rows]


def group_by_month(rows: list[Day]) -> dict[str, list[float]]:
    """Split: one list of temperatures for each month. Gaps are left out."""
    groups: dict[str, list[float]] = {}
    for row in rows:
        values = groups.setdefault(row.month, [])
        if row.degrees is not None:
            values.append(row.degrees)
    return groups


def averages(groups: dict[str, list[float]]) -> dict[str, float | None]:
    """Apply and combine: one number for each month, or None for a month without any temperature."""
    return {month: sum(values) / len(values) if values else None for month, values in groups.items()}
