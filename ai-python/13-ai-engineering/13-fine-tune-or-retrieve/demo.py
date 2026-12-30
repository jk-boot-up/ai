"""Follows letters through a post room in which the trays only have colours."""

from post import KNOWN, NEW, RULES, Trained, exam, look_up, with_examples, with_rules, without_help


def main() -> None:
    n = len(NEW)
    print("Trays with colours")
    print(f"  {len(KNOWN)} letters are already sorted, and {n} new ones have come")
    print(f"  {NEW[0][0]} -> {NEW[0][1]}")
    print(f"  asked without any help: {exam(without_help)[0]} of {n} right")

    a, b, trained = exam(with_rules), exam(with_examples), Trained()
    c = exam(trained)
    print("\nWrite down the rules")
    print(f"  {', '.join(f'{k} for {v}' for k, v in RULES.items())}")
    print(f"  right: {a[0]} of {n}")

    print("\nLook up similar letters")
    print(f"  {NEW[9][0]}")
    for t, tray in look_up(NEW[9][0], 2):
        print(f"    similar: {t} -> {tray}")
    print(f"  right: {b[0]} of {n}")

    print("\nTrain a small layer")
    print(f"  {trained.layer.coef_.size + 5:,} numbers are learned from {len(KNOWN)} letters")
    print(f"  right: {c[0]} of {n}")

    print("\nThe colours are exchanged")
    swap = {"blue": "red", "red": "blue"}
    new = [(t, swap.get(k, k)) for t, k in NEW]
    rules = {swap.get(k, k): v for k, v in RULES.items()}
    known = [(t, swap.get(k, k)) for t, k in KNOWN]
    print(f"  rules rewritten:      {exam(lambda t: with_rules(t, rules), new)[0]} of {n}")
    print(f"  examples relabelled:  {exam(lambda t: with_examples(t, known), new)[0]} of {n}")
    print(f"  the old layer:        {exam(trained, new)[0]} of {n}")
    print(f"  trained again:        {exam(Trained(known), new)[0]} of {n}")

    print("\nCompare all three")
    print("  way             right   read for each letter")
    for name, (right, read) in (("rules", a), ("similar letters", b), ("trained layer", c)):
        print(f"  {name:<15} {right:>5}   {read:>20.0f}")


if __name__ == "__main__":
    main()
