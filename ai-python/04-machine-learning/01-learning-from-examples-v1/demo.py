"""Follows two pupils who learn which apples taste good, and an exam that finds out who has understood it."""

import random

from exam import Memory, Rule, mark, pick_apples, split


def main() -> None:
    rng = random.Random(3)
    apples = pick_apples(200, rng)
    print("Two hundred apples")
    for a in apples[:4]:
        print(f"  red {a.red:>4}, soft {a.soft:>4}: {'good' if a.good else 'bad'}")

    train, check, test = split(apples, rng)
    print("\nThree piles")
    print(f"  to learn from: {len(train)}, to choose with: {len(check)}, for the exam: {len(test)}")

    memory, rule = Memory().learn(train), Rule().learn(train)
    print("\nTwo pupils learn")
    print(f"  Memo knows {len(memory.known)} apples by heart")
    print(f"  Ruth has found a rule: good if red is more than soft plus {rule.margin:g}")

    print("\nAsked about the apples they have learned from")
    print(f"  Memo {mark(memory, train):.0%}, Ruth {mark(rule, train):.0%}")

    print("\nAsked about new apples")
    print(f"  Memo {mark(memory, check):.0%}, Ruth {mark(rule, check):.0%}")

    print("\nThe exam")
    print(f"  Ruth was chosen; on apples that nobody has touched so far: {mark(rule, test):.0%}")

    print("\nWhen the exam questions leak out")
    cheat = Memory().learn(train + test)
    print(f"  Memo has seen the exam before: {mark(cheat, test):.0%}, and on 1,000 fresh apples {mark(cheat, pick_apples(1000, rng)):.0%}")

    print("\nHow many examples are enough")
    fresh = pick_apples(5000, rng)
    for n in (5, 20, 100, 500):
        marks = [mark(Rule().learn(pick_apples(n, rng)), fresh) for _ in range(20)]
        print(f"  {n:>3} apples to learn from: Ruth gets {sum(marks) / 20:.0%}")


if __name__ == "__main__":
    main()
