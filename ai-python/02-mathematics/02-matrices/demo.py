"""Follows a small bakery: from the orders of the guests to the shopping list, and back again."""

import time

import numpy as np
from kitchen import identity, times, times_vector, turned, undo_two_by_two

RECIPES = [[200.0, 100.0], [3.0, 5.0]]                 # grams of flour, and eggs, for one bread and for one cake
ORDERS = [[2.0, 1.0, 0.0], [1.0, 3.0, 2.0]]            # breads, and cakes, on Friday, Saturday and Sunday


def show(name: str, row: list[float]) -> None:
    print(f"  {name:<9}" + "".join(f"{v:>7g}" for v in row))


def main() -> None:
    print("A recipe book as a grid")
    print("             bread   cake")
    show("flour", RECIPES[0])
    show("eggs", RECIPES[1])

    print("\nOne order")
    friday = [row[0] for row in ORDERS]
    print(f"  Friday: {friday[0]:g} breads and {friday[1]:g} cake")
    print(f"  flour: 200 * {friday[0]:g} + 100 * {friday[1]:g} = {times_vector(RECIPES, friday)[0]:g} grams")
    print(f"  eggs:  3 * {friday[0]:g} + 5 * {friday[1]:g} = {times_vector(RECIPES, friday)[1]:g}")

    print("\nThree days at once")
    print("             Friday  Saturday  Sunday")
    for name, row in zip(("flour", "eggs"), times(RECIPES, ORDERS), strict=True):
        print(f"  {name:<9}{row[0]:>8g}{row[1]:>10g}{row[2]:>8g}")

    print("\nThe shapes have to fit")
    print("  2 by 2 times 2 by 3 gives 2 by 3: the two inner numbers are the same")
    try:
        times(ORDERS, RECIPES)
    except ValueError as error:
        print(f"  the other way round it does not work: {error}")
    print(f"  turned, the orders have {len(turned(ORDERS))} rows and {len(turned(ORDERS)[0])} columns")

    print("\nBack from the shopping list to the order")
    back = undo_two_by_two(RECIPES)
    print(f"  500 grams of flour and 11 eggs were used: {[round(v, 6) for v in times_vector(back, [500.0, 11.0])]} breads and cakes")
    print(f"  recipe, then undone, changes nothing: {[[round(v, 6) + 0.0 for v in row] for row in times(back, RECIPES)] == identity(2)}")

    print("\nWhat it costs")
    for n in (10, 100, 1000):
        print(f"  two grids of {n:>4} by {n:<4}: {n ** 3:>13,} multiplications")
    a = np.random.default_rng(0).normal(size=(120, 120))
    start = time.perf_counter()
    slow = times(a.tolist(), a.tolist())
    middle = time.perf_counter()
    fast = a @ a
    end = time.perf_counter()
    print(f"  NumPy gives the same: {np.allclose(slow, fast)}, more than ten times as fast: {(middle - start) > 10 * (end - middle)}")


if __name__ == "__main__":
    main()
