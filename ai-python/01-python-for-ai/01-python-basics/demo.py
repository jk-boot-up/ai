"""Follows one morning in a small shop, from lines of text to the answer: what brings in the most money?"""

from sales import Sale, best_first, income_by_item, income_with_lists, read_all, read_sale

MORNING = ["apple, 3, 0.50", "bread, 1, 2.00", "apple, 2, 0.50", "milk, two, 1.20", "bread, 2, 2.00", "Milk, 1, 1.20"]


def euros(cents: int) -> str:
    return f"{cents / 100:.2f}"


def main() -> None:
    print("The till writes lines of text")
    for line in MORNING:
        print(f"  {line}")

    print("\nA line becomes a sale")
    sale = read_sale(MORNING[0])
    print(f"  the text: {MORNING[0]!r}")
    print(f"  the sale: item {sale.item!r}, count {sale.count}, price {sale.cents} cents")
    print(f"  its total: {sale.count} times {sale.cents} is {sale.total} cents")

    print("\nOne line makes no sense")
    sales, bad = read_all(MORNING)
    print(f"  could not be read: {bad}")
    print(f"  read: {len(sales)} of {len(MORNING)} lines, and the program did not stop")

    print("\nOne box for each item")
    income: dict[str, int] = {}
    for sale in sales:
        income[sale.item] = income.get(sale.item, 0) + sale.total
        print(f"  {sale.item:<6} {sale.total:>4} cents more, so now {income}")

    print("\nThe answer")
    for item, cents in best_first(income_by_item(sales)):
        print(f"  {item:<6} {euros(cents):>5}")

    print("\nWhy the boxes have names")
    n = 10_000
    one_item = [Sale("apple", 1, 50)] * n
    many = [Sale(f"item {i % 100}", 1, 50) for i in range(n)]
    all_different = [Sale(f"item {i}", 1, 50) for i in range(n)]
    print(f"  {n:,} sales, added up by searching a list of names:")
    mornings = {"best: always the same item": one_item, "average: 100 different items": many, "worst: every item is different": all_different}
    for name, some in mornings.items():
        found, steps = income_with_lists(some)
        assert found == income_by_item(some)
        print(f"  {name:<31} {steps:>10,} comparisons")
    print(f"  with a dictionary: {n:,} steps, every time")


if __name__ == "__main__":
    main()
