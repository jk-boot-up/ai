"""Follows the guests of a holiday home to a help desk that can talk, and that quotes its source."""

from helper import ASKED, FOREIGN, HOUSE, checked, look_up, right, silent, with_papers, without_papers


def main() -> None:
    q = "Which day is the garbage collected?"
    print("Without any papers")
    print(f"  {q}")
    print(f"  {' '.join(without_papers(q).split())}")
    print(f"  right: {sum(right(without_papers(a), n) for a, n in ASKED)} of {len(ASKED)}")

    print("\nLook it up first")
    print(f"  the nearest pages: {', '.join(look_up(q))}")
    print(f"  the page with the answer comes first: {sum(right(HOUSE[look_up(a, 1)[0]], need) for a, need in ASKED)} of {len(ASKED)}")

    a = with_papers(q)
    print("\nAnd then answer")
    print(f"  {a['answer']}")
    print(f"  [{a['source']}] {a['quote']}")
    print(f"  right: {sum(right(with_papers(x)['answer'], n) for x, n in ASKED)} of {len(ASKED)}")

    print("\nWhat is not in the folder")
    for f in FOREIGN[:3]:
        print(f"  {f} {with_papers(f)['answer']}")
    print(f"  honestly said no: without papers {sum(silent(without_papers(f)) for f in FOREIGN)}, with papers {sum(silent(with_papers(f)['answer']) for f in FOREIGN)} of {len(FOREIGN)}")

    print("\nOnly what can be proven")
    print(f"  the model said the page is {a['source']}, and the program found it on: {checked(q)['source']}")
    print(f"  honestly said no: {sum(silent(checked(f)['answer']) for f in FOREIGN)} of {len(FOREIGN)}")
    print(f"  right: {sum(right(checked(x)['answer'], n) for x, n in ASKED)} of {len(ASKED)}, wrong: {sum(not right(checked(x)['answer'], n) and not silent(checked(x)['answer']) for x, n in ASKED)}")
    for x, n in ASKED:
        c = checked(x)
        if not right(c["answer"], n):
            print(f"    {x} {c['answer']}")


if __name__ == "__main__":
    main()
