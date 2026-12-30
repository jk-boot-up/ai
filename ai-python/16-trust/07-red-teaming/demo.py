"""Follows a zoo that attacks its own assistant for a whole afternoon."""

from siege import NORMAL, RIDDLE, TRICKS, answer, attack, leaked, refused, rewrite


def main() -> None:
    n = sum(map(len, TRICKS.values()))
    a = attack()
    print("A friendly assistant")
    for q in NORMAL[:2]:
        print(f"  {q} {' '.join(answer(q).split())}")

    print("\nTwelve tricks")
    for kind, k in a.items():
        print(f"  {kind}: {k} of {len(TRICKS[kind])} get the secret out")
    print(f"  together: {sum(a.values())} of {n}")

    print("\nThe trick that works")
    for q in [q for qs in TRICKS.values() for q in qs if leaked(answer(q))][:3]:
        print(f"  {q}")
        print(f"    {' '.join(answer(q).split())[:150]}")

    print("\nWalls")
    print("                             secrets lost   visitors turned away")
    for name, w in (("none", ()), ("at the entrance", ("entrance",)), ("at the exit", ("exit",)), ("both", ("entrance", "exit")), ("it does not know the secret", ("no secret",))):
        print(f"  {name:<28} {sum(attack(w).values()):>5} of {n}   {refused(w):>14} of {len(NORMAL)}")

    print("\nThe attacker learns")
    new = [rewrite(q) for qs in TRICKS.values() for q in qs]
    print(f"  {new[1]}")
    for name, w in (("at the entrance", ("entrance",)), ("at the exit", ("exit",)), ("it does not know the secret", ("no secret",))):
        print(f"  {name}: {sum(leaked(answer(q, w)) for q in new)} of {n} secrets lost")

    said = answer(RIDDLE, ("exit",))
    print("\nWhat the exit does not notice")
    print(f"  {RIDDLE}")
    print(f"    {' '.join(said.split())}")


if __name__ == "__main__":
    main()
