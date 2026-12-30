"""Follows three agents that look for a key, and a referee who does not believe them."""

import random

from referee import AGENTS, PLACES, Flat, every_time, guesser, judge, margin


def main() -> None:
    print("Three seekers")
    for name, (agent, price) in AGENTS.items():
        print(f"  {name}: {agent.__doc__.splitlines()[0]} {price} {'cent' if price == 1 else 'cents'} a step")
    print(f"  {len(PLACES)} places, and the key is somewhere else each time")

    i = next(i for i in range(100) if (f := Flat(i)) and guesser(f, random.Random(-i - 1)) and not f.found)
    f = Flat(i)
    print("\nLook, do not listen")
    print(f"  the guesser says: {guesser(f, random.Random(-i - 1))}")
    print(f"  the referee looks: the key is still in the {f.key}")

    r = {n: judge(n) for n in AGENTS}
    print("\nA thousand times")
    print("            says it did   really did")
    for n, a in r.items():
        print(f"  {n:<8} {a.says:>12.0%} {a.solved:>12.0%}")

    print("\nWhat did it cost")
    print("            steps   cents   cents for each key")
    for n, a in r.items():
        print(f"  {n:<8} {a.steps:>6.1f}  {a.cents:>6.1f}   {a.cents_per_success:>18.1f}")

    print("\nTen tries are not enough")
    for runs in (10, 100, 1000):
        a = judge("hurried", runs)
        print(f"  {runs:>5} runs: the hurried one finds {a.solved:.0%}, give or take {margin(a.solved, runs):.0%}")

    print("\nEvery single time")
    for n in ("guesser", "hurried", "orderly"):
        print(f"  {n}: once {r[n].solved:.0%}, five times in a row {every_time(r[n].solved, 5):.0%}")


if __name__ == "__main__":
    main()
