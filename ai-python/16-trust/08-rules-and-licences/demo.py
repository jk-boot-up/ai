"""Follows a small company that wants to build a plant doctor, and first reads the labels."""

from label import KINDS, LEARN, SELL, Part, Plan, card, check, duties, without

PARTS = [
    Part("leaf pictures", "free, name the author", "data", "", "the botanical garden"), Part("garden forum", "no label", "data", "without asking"),
    Part("plant book", "not for business", "data", "", "Ada Moss"), Part("letters from customers", "public", "data", "with consent"),
    Part("small language model", "open model with conditions", "model", "", "a research lab"),
]


def main() -> None:
    print("Read the label")
    for k in KINDS:
        a = KINDS[k]
        print(f"  {k:<27} sell: {'yes' if SELL in a else 'no':<3}  train: {'yes' if LEARN in a else 'no'}")

    plan = Plan("plant doctor", PARTS, about="help desk")
    v = check(plan)
    print("\nFive ingredients")
    print(f"  {', '.join(p.name for p in PARTS)}")
    print(f"  may it be built and sold? {'yes' if v.go else 'no'}")
    for s in v.stop:
        print(f"    {s}")

    better = without(without(plan, "garden forum"), "plant book", Part("plant lexicon", "free, name the author", "data", "", "a group of volunteers"))
    v = check(better)
    print("\nOther ingredients")
    print("  the forum is left out, and a free lexicon takes the place of the book")
    print(f"  may it be built and sold? {'yes' if v.go else 'no'}")
    print("  what still has to be done:")
    for d in v.do:
        print(f"    {d}")

    free = without(better, "", Part("open encyclopedia", "free, and it stays free", "data", "", "its authors"))
    print("\nFree means different things")
    for closed in (True, False):
        free.closed = closed
        print(f"  with the open encyclopedia, {'kept secret' if closed else 'open for everybody'}: {'yes' if check(free).go else 'no'}")

    print("\nThe same model, another job")
    for about in ("help desk", "medicine", "grading people by their behaviour"):
        level, do = duties(about)
        p = Plan("x", better.parts, about=about)
        print(f"  {about}: {level}, {', '.join(do) if check(p).go else 'must not be built'}")

    print("\nA label of our own")
    for line in card(better):
        print(f"  {line}")


if __name__ == "__main__":
    main()
