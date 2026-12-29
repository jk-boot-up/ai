"""Follows a child who sells lemonade and looks for the best price, one small change after another."""

from descent import descend, loss_slope, profit


def main() -> None:
    print("Which price is the best")
    for price in (1, 2, 3, 4, 5):
        print(f"  price {price}: {100 - 20 * price:>2} cups sold, profit {profit(price):>2g}")

    print("\nThe profit upside down")
    for price in (1.5, 3.0, 4.0):
        print(f"  price {price:g}: loss {-profit(price):g}, slope {loss_slope(price) + 0.0:g}")

    print("\nOne step after another")
    walk = descend(loss_slope, start=1.0, rate=0.01)
    for i, price in enumerate(walk.places[:6]):
        print(f"  price {price:.2f}, profit {profit(price):.2f}" + ("" if i else "  the start"))
    print(f"  ... after {walk.steps} steps: price {walk.places[-1]:.2f}, profit {profit(walk.places[-1]):.2f}")

    print("\nHow long should a step be")
    for name, rate in (("far too small", 0.0001), ("careful", 0.01), ("just right", 0.025), ("a little too large", 0.048), ("far too large", 0.06)):
        walk = descend(loss_slope, 1.0, rate)
        print(f"  {name:<19} {walk.ended} after {walk.steps} steps, first prices {', '.join(f'{p:.2f}' for p in walk.places[1:4])}")

    print("\nTwo valleys")
    def slope_of_two_valleys(x: float) -> float:
        return 4 * x**3 - 12 * x + 2          # the slope of x^4 - 6x^2 + 2x

    for start in (-3.0, 0.5, 3.0):
        place = descend(slope_of_two_valleys, start, 0.01).places[-1]
        print(f"  from {start:>4g} down to {place:.2f}, height {place**4 - 6 * place**2 + 2 * place:.2f}")


if __name__ == "__main__":
    main()
