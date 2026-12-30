"""Follows the lemonade stand again, now with a library that asks a thousand stands at once."""

import torch
from engine import Doubt, climb, profit, remembered, second_slope, slopes


def main() -> None:
    torch.set_num_threads(2)
    price, lemons = slopes(profit, 2.0, 3.0)
    print("The same answers")
    print(f"  one more on the price: {price.item():+.1f}; one more lemon: {lemons.item():+.1f}")

    result = profit(torch.tensor(2.0, requires_grad=True), torch.tensor(3.0, requires_grad=True))
    print("\nWhat it remembers")
    print(f"  {' <- '.join(remembered(result)[:6])} ...")

    print("\nA thousand stands at once")
    prices = torch.linspace(1, 6, 1000, dtype=torch.float64, requires_grad=True)
    profit(prices, torch.tensor(3.0)).sum().backward()
    turn = prices[prices.grad > 0][-1].item()
    print(f"  {len(prices.grad):,} slopes in one walk back; the profit rises up to a price of {turn:.2f}, and then it falls")

    print("\nWalk uphill")
    p, n, best = climb(2.0, 3.0, 300)
    print(f"  after 300 steps: price {p:.2f}, lemons {n:.2f}, profit {best:.1f}")

    print("\nTwo traps")
    x = torch.tensor(3.0, requires_grad=True)
    for _ in range(3):
        (x * x).backward()
    print(f"  asked three times without clearing: {x.grad.item():.0f} in place of 6")
    with torch.no_grad():
        y = x * x
    print(f"  without a memory, nothing can come back: {y.requires_grad}")

    print("\nThe slope of the slope")
    first, second = second_slope(lambda v: v**3, 3.0)
    print(f"  x to the power of three at 3: slope {first:.0f}, and this slope grows by {second:.0f}")

    print("\nA rule of our own")
    z = torch.tensor(2.3, requires_grad=True)
    out = Doubt.apply(z) * 5
    out.backward()
    print(f"  2.3 is rounded, so the result is {out.item():.0f}, but the slope {z.grad.item():.0f} still comes back")


if __name__ == "__main__":
    main()
