"""Follows two friends who want to know whether they will play tennis today."""

import random

from tree import decide, disorder, gain, grow, leaves, show

QUESTIONS = ["sky", "heat", "air", "wind"]
# fourteen days from the past: sky, heat, air, wind, and whether they played
DAYS = """sunny hot humid weak no
sunny hot humid strong no
cloudy hot humid weak yes
rainy mild humid weak yes
rainy cool dry weak yes
rainy cool dry strong no
cloudy cool dry strong yes
sunny mild humid weak no
sunny cool dry weak yes
rainy mild dry weak yes
sunny mild dry strong yes
cloudy mild humid strong yes
cloudy hot dry weak yes
rainy mild humid strong no"""


def data() -> tuple[list[dict[str, str]], list[str]]:
    rows = [line.split() for line in DAYS.splitlines()]
    return [dict(zip(QUESTIONS, row, strict=False)) for row in rows], [row[4] for row in rows]


def many(n: int, seed: int) -> tuple[list[dict[str, str]], list[str]]:
    """More made-up days with the same rule, plus useless facts, and a surprise in one of eight days."""
    rng = random.Random(seed)
    days = [{"sky": rng.choice(["sunny", "cloudy", "rainy"]), "air": rng.choice(["humid", "dry"]), "wind": rng.choice(["weak", "strong"]), **{f"useless {i}": rng.choice("abc") for i in range(4)}} for _ in range(n)]
    rule = [d["sky"] == "cloudy" or (d["sky"] == "sunny" and d["air"] == "dry") or (d["sky"] == "rainy" and d["wind"] == "weak") for d in days]
    return days, ["yes" if r != (rng.random() < 0.125) else "no" for r in rule]


def main() -> None:
    days, answers = data()
    print("Fourteen days")
    for day, answer in list(zip(days, answers, strict=True))[:3]:
        print(f"  {', '.join(day.values())}: {answer}")
    print(f"  they played on {answers.count('yes')} of {len(answers)} days, disorder {disorder(answers):.2f}")

    print("\nWhich question clears up the most")
    for q in QUESTIONS:
        print(f"  {q:<5} {gain(days, answers, q):.2f}")

    tree = grow(days, answers, QUESTIONS)
    print("\nThe tree")
    for line in show(tree):
        print(f"  {line}")

    print("\nToday")
    today = {"sky": "sunny", "heat": "hot", "air": "dry", "wind": "strong"}
    print(f"  {', '.join(today.values())}: {decide(tree, today)}")
    print(f"  right on all fourteen days: {all(decide(tree, d) == a for d, a in zip(days, answers, strict=True))}")

    print("\nA tree that grows too far")
    known, new = many(200, 1), many(2000, 2)
    for deepest in (1, 2, 3, 7):
        t = grow(*known, list(known[0][0]), deepest)
        marks = [sum(decide(t, d) == a for d, a in zip(*part, strict=True)) / len(part[0]) for part in (known, new)]
        print(f"  at most {deepest} questions: {leaves(t):>3} leaves, known days {marks[0]:.0%}, new days {marks[1]:.0%}")


if __name__ == "__main__":
    main()
