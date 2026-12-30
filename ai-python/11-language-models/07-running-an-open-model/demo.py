"""Follows the question whether a real language model would run on the computer at home."""

from fits import COMPUTERS, GB, MODELS, as_text, at_most, fits, largest, needs


def main() -> None:
    small, middle = MODELS[1], MODELS[2]
    home = COMPUTERS[0]
    print("A file full of numbers")
    for bits, name in ((16, "as trained"), (8, "half"), (4.5, "packed")):
        print(f"  the middle model, {name:<10} {middle.file(bits) / GB:>5.1f} GB")

    print("\nDoes it fit")
    print(f"  {'needs':<24}" + "".join(f"{m.name:>12}" for m in MODELS))
    print(f"  {'GB':<24}" + "".join(f"{needs(m):>12.1f}" for m in MODELS))
    for c in COMPUTERS:
        print(f"  {c.name:<24}" + "".join(f"{'yes' if fits(m, c) else 'no':>12}" for m in MODELS))

    print("\nThe conversation needs room, too")
    for words in (1000, 10_000, 100_000):
        print(f"  {words:>7,} word pieces with the small model: {small.talk(words) / GB:>4.1f} GB")

    print("\nHow fast can it be")
    print(f"  {home.name}, small model: at most {at_most(small, home):.0f} word pieces a second")
    print(f"  {home.name}, middle model: at most {at_most(middle, home):.1f}, because a part of it has to come from the disk")
    print(f"  {COMPUTERS[2].name}, middle model: at most {at_most(middle, COMPUTERS[2]):.0f}")

    print("\nHow it is spoken to")
    print(f"  {as_text([('system', 'be brief'), ('user', 'why is the sky blue')])}")

    print("\nWhat you need")
    for c in COMPUTERS:
        print(f"  {c.name:<24} up to: {largest(c)}")


if __name__ == "__main__":
    main()
