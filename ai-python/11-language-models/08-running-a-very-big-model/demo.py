"""Plans the move of a giant into its new home, and rehearses it on a small computer."""

import random

import torch
from giant import BIG, GIANT, SMALL, Chip, chips, command, for_notes, for_weights, one_after_the_other, one_floor, pace, queue, side_by_side


def main() -> None:
    print("Does it fit")
    for p in (SMALL, BIG, GIANT):
        print(f"  {p.name:<19} {p.weights:>4} billion weights: 16 bits {for_weights(p, 16):>6,.0f} GB, 8 bits {for_weights(p, 8):>4,.0f} GB, 4 bits {for_weights(p, 4):>4,.0f} GB")

    print("\nWhat it has to remember")
    for people, words in ((1, 8000), (50, 8000), (50, 100_000)):
        print(f"  {BIG.name}, {people:>2} people with {words:>7,} words each: {for_notes(BIG, words, people):>7,.1f} GB")

    print("\nHow many chips")
    for p, bits in ((SMALL, 16), (BIG, 16), (BIG, 4), (GIANT, 8)):
        print(f"  {p.name:<19} {bits:>2} bits, 50 people with 8,000 words: {chips(p, bits, 8000, 50):>2} chips with 80 GB each")

    print("\nHow fast")
    print(f"  small, 4 bits, on a small computer: {pace(SMALL, 4, 70):.0f} words a second")
    print(f"  big, 4 bits, there (if it fitted):  {pace(BIG, 4, 70):.0f}")
    print(f"  big, 16 bits, on 4 chips:           {pace(BIG, 16, 2000, 4):.0f}")
    print(f"  giant, 8 bits, on 16 chips:         at most {pace(GIANT, 8, 2000, 16):,.0f}")

    g = torch.Generator().manual_seed(0)
    x = torch.randn(3, 64, generator=g)
    floors = [(torch.randn(64, 256, generator=g) / 16, torch.randn(256, 64, generator=g) / 16) for _ in range(8)]
    alone = x
    for up, down in floors:
        alone = one_floor(alone, up, down)
    print("\nA rehearsal")
    cs = [Chip() for _ in range(4)]
    y = x
    for up, down in floors:
        y = side_by_side(y, up, down, cs)
    print(f"  side by side on 4 chips: the same result {torch.allclose(y, alone, atol=1e-4)}; each keeps {cs[0].tables['up'].numel() * 2 * 8:,} of {64 * 256 * 2 * 8:,} weights, and gets {cs[0].received:,} numbers")
    cs = [Chip() for _ in range(4)]
    y = one_after_the_other(x, floors, cs)
    print(f"  one after the other:     the same result {torch.allclose(y, alone, atol=1e-4)}; each keeps two of eight floors, and gets {cs[1].received:,} numbers")

    print("\nNobody has to wait")
    r = random.Random(0)
    answers = [r.choice([20, 40, 60, 400]) for _ in range(64)]
    for name, at_once in (("in groups of 8", False), ("whoever is free moves up", True)):
        steps, busy = queue(answers, 8, at_once)
        print(f"  {name:<25} {steps:>5,} steps, {busy:.0%} of the places are busy")

    print("\nStart it for real")
    print(f"  {command(BIG, 4, 8000, 'meta-llama/Llama-3.3-70B-Instruct')}")
    print("  needs: 4 graphics chips with 80 GB each, 256 GB of ordinary memory, 200 GB of disk space")


if __name__ == "__main__":
    main()
