"""Follows a phone that learns from 36 short messages which word comes next."""

import random

from phone import MESSAGES, Phone

NEW = ["i am at the cinema", "can you call me tomorrow", "the bus is late today", "see you at the cinema", "we will call you soon"]


def main() -> None:
    p = Phone(3)
    print("Count what comes next")
    print(f"  {len(MESSAGES)} messages, {len(p.words) - 1} different words")
    seen = Phone(2).after[("the",)]
    print("  after \"the\": " + ", ".join(f"{w} {n}" for w, n in seen.most_common()))

    print("\nThe words above the keyboard")
    for text in ("", "i am", "see you", "do you want"):
        print(f"  {text + ' ...':<16} " + ", ".join(f"{w} {c:.0%}" for w, c in p.suggest(text)))

    print("\nNever seen before")
    print(f"  \"cinema\" after \"at the\": counted {p.after[('at', 'the')]['cinema']} time, {p.chance('cinema', ('at', 'the')):.0%}")
    print(f"  \"pizza\" after \"at the\": counted {p.after[('at', 'the')]['pizza']} times, but still {p.chance('pizza', ('at', 'the')):.1%}")

    print("\nHow long a memory")
    for n in (1, 2, 3, 5):
        q = Phone(n)
        print(f"  {n - 1} words back: wavers between {q.surprise(MESSAGES):>4.1f} words on known messages, {q.surprise(NEW):>4.1f} on new ones")

    print("\nThe phone writes by itself")
    for courage in (0.3, 1.0, 3.0):
        r = random.Random(4)
        print(f"  courage {courage}: " + " / ".join(p.write("i", r, courage) for _ in range(3)))

    print("\nIt does not understand")
    text = "the bus is late so i am"
    print(f"  {text} ... {p.suggest(text)[0][0]}")
    print(f"  the bus is early so i am ... {p.suggest('the bus is early so i am')[0][0]}")


if __name__ == "__main__":
    main()
