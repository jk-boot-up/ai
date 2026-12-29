"""Reads a small shop's sales from text, adds them up, and says what sold best."""

from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Sale:
    """One line of the till: what was sold, how many, and the price of one in cents."""

    item: str
    count: int
    cents: int

    @property
    def total(self) -> int:
        return self.count * self.cents


def read_sale(line: str) -> Sale:
    """Turns a line such as "apple, 3, 0.50" into a Sale. Raises ValueError for a line that makes no sense."""
    parts = [part.strip() for part in line.split(",")]
    if len(parts) != 3:
        raise ValueError(f"needs three parts, has {len(parts)}: {line!r}")
    item, count, price = parts
    sale = Sale(item.lower(), int(count), round(float(price) * 100))
    if not item or sale.count <= 0 or sale.cents < 0:
        raise ValueError(f"makes no sense: {line!r}")
    return sale


def read_all(lines: list[str]) -> tuple[list[Sale], list[str]]:
    """The good sales, and the lines that could not be read. One bad line does not stop the others."""
    sales, bad = [], []
    for line in lines:
        try:
            sales.append(read_sale(line))
        except ValueError:
            bad.append(line)
    return sales, bad


def income_by_item(sales: list[Sale]) -> dict[str, int]:
    """Adds up the cents of each item. One walk through the list: O(n) time, one entry for each item."""
    income: dict[str, int] = defaultdict(int)
    for sale in sales:
        income[sale.item] += sale.total
    return dict(income)


def income_with_lists(sales: list[Sale]) -> tuple[dict[str, int], int]:
    """The same without a dictionary: searches a list of names for each sale. Also returns the comparisons it took."""
    names: list[str] = []
    cents: list[int] = []
    comparisons = 0
    for sale in sales:
        for i, name in enumerate(names):
            comparisons += 1
            if name == sale.item:
                cents[i] += sale.total
                break
        else:
            names.append(sale.item)
            cents.append(sale.total)
    return dict(zip(names, cents)), comparisons


def best_first(income: dict[str, int]) -> list[tuple[str, int]]:
    """The items with the highest income first."""
    return sorted(income.items(), key=lambda pair: (-pair[1], pair[0]))
