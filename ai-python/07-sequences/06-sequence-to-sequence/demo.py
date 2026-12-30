"""Follows an office in which dates arrive in every possible form, and must all look the same."""

import torch
from dates import LETTERS, Translator, learn, numbers, pairs, right


def main() -> None:
    torch.set_num_threads(1)
    data, new = pairs(5000, 0), pairs(500, 1)
    print("Dates from everywhere")
    for a, b in data[:4]:
        print(f"  {a:<20} -> {b}")
    row = numbers([data[0][0]])[0].tolist()
    print(f"  the network sees numbers: {row[:8]} ..., from {len(LETTERS)} signs")

    net = Translator()
    print("\nTwo networks")
    print(f"  {sum(p.numel() for p in net.parameters()):,} weights; one thought of {net.reader.hidden_size} numbers between reader and writer")
    print(f"  before learning: {data[0][0]} -> {net.translate([data[0][0]])[0]!r}")

    h = learn(net, data)
    print("\nIt learns")
    print(f"  surprise for each letter {h[0]:.2f} -> {h[-1]:.3f}")
    print(f"  {right(net, new):.1%} of 500 new dates right to the last letter")

    print("\nNew dates")
    asked = ["29 february 2024", "may 1, 2026", "31.12.1999", "3. oct 2010"]
    for a, b in zip(asked, net.translate(asked), strict=True):
        print(f"  {a:<20} -> {b}")

    print("\nWhat it has never learned")
    strange = ["2026, may 1", "the 1st of may 2026", "1 may 1850"]
    for a, b in zip(strange, net.translate(strange), strict=True):
        print(f"  {a:<20} -> {b}")


if __name__ == "__main__":
    main()
