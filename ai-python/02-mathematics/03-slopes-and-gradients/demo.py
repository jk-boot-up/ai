"""Follows a walker in the fog who can only feel how steep the ground is under the feet."""

from slopes import chain, gradient, hill, slope, valley


def main() -> None:
    print("A path in the fog")
    print("  height at 0, 1, 2, 3, 4, 5: " + ", ".join(f"{hill(x):g}" for x in range(6)))

    print("\nOne step up, one step along")
    for step in (1.0, 0.1, 0.01):
        up = hill(1 + step) - hill(1)
        print(f"  from 1, a step of {step:<4} changes the height by {up:.4f}, which is {up / step:.2f} for each step along")
    print(f"  the slope at 1 is {slope(hill, 1):.2f}")

    print("\nThe slope tells the way")
    for x in (1, 3, 5):
        s = round(slope(hill, x), 4) + 0.0
        way = "downhill is ahead" if s < 0 else "downhill is behind" if s > 0 else "flat: the lowest place"
        print(f"  at {x}: slope {s:g}, {way}")

    print("\nA landscape has more than one direction")
    place = [2.0, 1.0]
    east, north = gradient(valley, place)
    print(f"  height {valley(place):g} at 2 east and 1 north")
    print(f"  slope towards the east: {east:.1f}, towards the north: {north:.1f}")
    print(f"  a small step against the gradient: height {valley([2 - 0.1 * east, 1 - 0.1 * north]):.2f}")
    print(f"  the same step towards the south alone: height {valley([2, 1 - 0.1 * north]):.2f}")

    print("\nOne change drives another")
    print("  fuel for each kilometre 2 cups, kilometres for each hour 50")
    print(f"  so fuel for each hour: {chain(2, 50):g} cups")
    outer = slope(lambda u: u**2, 6)
    inner = slope(lambda x: 3 * x, 2)
    print(f"  the square of 3 times x, at 2: {outer:.0f} times {inner:.0f} is {chain(outer, inner):.0f}, and measured {slope(lambda x: (3 * x) ** 2, 2):.0f}")

    print("\nWhat measuring costs")
    calls = 0

    def counted(point: list[float]) -> float:
        nonlocal calls
        calls += 1
        return sum(v * v for v in point)

    for n in (2, 100, 10_000 // 10):
        calls = 0
        gradient(counted, [1.0] * n)
        print(f"  {n:>5,} directions: {calls:>5,} times measured")
    print(f"  a step of 0.1 is off by {abs((hill(1.1) - hill(1)) / 0.1 - -4):.2f}, one of 1e-16 finds {(hill(1 + 1e-16) - hill(1)) / 1e-16:.0f}")


if __name__ == "__main__":
    main()
