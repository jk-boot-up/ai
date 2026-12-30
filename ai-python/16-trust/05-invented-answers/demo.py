"""Follows a model that knows an answer to everything, even about countries that do not exist."""

from truth import INVENTED, KNOWN, agreement, core, honest, judge, say, with_paper

PAPER = "The town of Quillhaven lies by the sea. It was founded by fishermen. Its first mayor was Edda Lorn, who built the harbour. Today, 4,000 people live there."


def main() -> None:
    print("An answer to everything")
    right = [core(say(t)) == core(a) for t, a in KNOWN]
    print(f"  {sum(right)} of {len(KNOWN)} questions about real things are answered correctly")
    for t in INVENTED[:4]:
        print(f"  {t}: {say(t)}")
    print("  none of these four things exists")

    print("\nAsk in five ways")
    for t in (KNOWN[0][0], INVENTED[3], INVENTED[5]):
        _, share, all_ = agreement(t)
        print(f"  {t}: {', '.join(all_)}: {share:.0%} the same")

    print("\nIt may say that it does not know")
    for t in (KNOWN[3][0], *INVENTED[:3]):
        print(f"  {t}: {honest(t) or 'I do not know'}")

    print("\nWhich way is the best?")
    print("                    real things let through   invented ones let through")
    print(f"  believe all       {len(KNOWN):>18} of {len(KNOWN)}   {len(INVENTED):>20} of {len(INVENTED)}")
    for name, way in (("may say no", "honest"), ("ask in five ways", "agreement"), ("both together", "both")):
        a, b = judge(way)
        print(f"  {name:<17} {a:>18} of {len(KNOWN)}   {b:>20} of {len(INVENTED)}")

    print("\nWith a paper in front of it")
    for q in ("Who was the first mayor of Quillhaven?", "How many people live there?", "What is the name of the football club there?"):
        a, proved = with_paper(q, PAPER)
        print(f"  {q} {a}, {'and the sentence is really there' if proved else 'but no sentence proves it'}")


if __name__ == "__main__":
    main()
