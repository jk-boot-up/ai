"""Follows somebody at a family party who tries to understand who is related to whom."""

from family import Knowledge, grow

PARENTS = [("Rosa", "Paul"), ("Rosa", "Eva"), ("Karl", "Paul"), ("Karl", "Eva"), ("Paul", "Lena"), ("Paul", "Max"), ("Eva", "Nina"), ("Jan", "Nina")]
OTHERS = [("Lena", "lives-in", "Rome"), ("Nina", "lives-in", "Rome"), ("Max", "lives-in", "Oslo"), ("Nina", "works-as", "baker"), ("Jan", "works-as", "teacher")]


def family() -> Knowledge:
    known = Knowledge()
    for parent, child in PARENTS:
        known.add(parent, "parent-of", child)
    for fact in OTHERS:
        known.add(*fact)
    return known


def main() -> None:
    known = family()
    print("Knowledge in small sentences")
    for fact in known.find(subject="Paul") + known.find(subject="Nina"):
        print(f"  {' '.join(fact)}")
    print(f"  {len(known.facts)} facts altogether")

    print("\nQuestions with a blank")
    print(f"  Paul parent-of ?   {', '.join(f[2] for f in known.find('Paul', 'parent-of'))}")
    print(f"  ? parent-of Nina   {', '.join(f[0] for f in known.find(None, 'parent-of', 'Nina'))}")
    print(f"  ? lives-in Rome    {', '.join(f[0] for f in known.find(None, 'lives-in', 'Rome'))}")

    print("\nQuestions with several blanks")
    for a in known.ask("?p parent-of ?c", "?c lives-in Rome"):
        print(f"  {a['?p']} has a child in Rome: {a['?c']}")

    print("\nNew facts from old ones")
    print(f"  {grow(known)} new facts, and none of them was typed in")
    print(f"  Lena cousin-of {', '.join(f[2] for f in known.find('Lena', 'cousin-of'))}")
    print(f"  Rosa grandparent-of {', '.join(f[2] for f in known.find('Rosa', 'grandparent-of'))}")

    print("\nHow are two people connected")
    for fact in family().connection("Max", "baker"):
        print(f"  {' '.join(fact)}")

    print("\nWhat is missing")
    print(f"  ? parent-of Lena   {', '.join(f[0] for f in known.find(None, 'parent-of', 'Lena'))}: her mother was never written down")


if __name__ == "__main__":
    main()
