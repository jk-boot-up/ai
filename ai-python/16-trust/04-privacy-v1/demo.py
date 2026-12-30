"""Follows a secret through a small town, and looks for ways of keeping it."""

import numpy as np
from secret import coarse, from_coins, guess_secret, hospital, off, practise, right, travel, unique, village, with_a_coin


def main() -> None:
    v = village()
    print("Names crossed out")
    print(f"  {len(v['ill']):,} people without names, {v['ill'].sum()} of them are ill")
    columns = ["postcode", "born", "woman"]
    print(f"  only one person fits postcode, year of birth and sex: {unique(v, columns):.0%} of all people")
    print(f"  with rougher data: {unique(coarse(v), columns):.0%}")

    print("\nThe spy who knows nearly everything")
    print(f"  with the exact number, they guess right in {guess_secret(None):.0%} of all cases")

    print("\nA little noise")
    print("  privacy     number is off by   the spy is right")
    for name, p in (("weak", 5.0), ("medium", 1.0), ("strong", 0.1)):
        print(f"  {name:<8}   {off(p, 240):>17.1f}   {guess_secret(p):>16.0%}")

    rng = np.random.default_rng(1)
    print("\nToss a coin")
    truth = rng.random(20_000) < 0.3
    said = with_a_coin(truth, rng)
    print(f"  asked {len(truth):,} people something embarrassing: {said.mean():.1%} said yes")
    print(f"  worked out from that: {from_coins(said):.1%}, and in truth it is {truth.mean():.1%}")
    few = rng.random(100) < 0.3
    print(f"  with only 100 people: {from_coins(with_a_coin(few, rng)):.0%} worked out, {few.mean():.0%} in truth")

    print("\nThe model travels")
    places, (tx, ty) = [hospital(60, s) for s in range(8)], hospital(5000, 77)
    alone = np.mean([right(practise(np.zeros(10), x, y, 300), tx, ty) for x, y in places])
    both = practise(np.zeros(10), np.vstack([x for x, _ in places]), np.concatenate([y for _, y in places]), 300)
    print(f"  8 hospitals with 60 patients each, every one on its own: {alone:.1%} right")
    print(f"  the model travels, and the data stay: {right(travel(places), tx, ty):.1%} right")
    print(f"  all the data in one place: {right(both, tx, ty):.1%} right")


if __name__ == "__main__":
    main()
