"""Follows a manual with a table under finished scissors."""

from scissors import MANUAL, PROGRAM, QUESTIONS, best, blind, by_headings, gentle, grade, programs


def one_line(text: str, n: int = 110) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[:n] + " ..."


def main() -> None:
    ways = {"closed eyes": blind(MANUAL), "gentle": gentle(MANUAL), "by headings": by_headings(MANUAL)}
    q = QUESTIONS[1][0]
    print("A manual with a table")
    print(f"  {len(MANUAL.splitlines())} lines, two levels of headings, and one table")
    print(f"  the question: {q}")

    print("\nCut gently")
    print(f"  {len(ways['gentle'])} pieces, the first one: {one_line(ways['gentle'][0])}")
    print(f"  complete answers: closed eyes {grade(ways['closed eyes'])}, gentle {grade(ways['gentle'])} of {len(QUESTIONS)}")

    print("\nA torn table")
    print(f"  the piece it finds: {one_line(best(ways['gentle'], [q])[0], 160)}")

    print("\nHeadings go along")
    print(f"  the piece it finds: {one_line(best(ways['by headings'], [q])[0], 260)}")
    print(f"  complete answers: {grade(ways['by headings'])} of {len(QUESTIONS)}, with {len(ways['by headings'])} pieces")

    print("\nA program is not a novel")
    for name, pieces in (("closed eyes", blind(PROGRAM)), ("for programs", programs(PROGRAM))):
        print(f"  {name}: " + " | ".join(f"{p.strip().splitlines()[0]} ... {p.strip().splitlines()[-1].strip()}" for p in pieces))


if __name__ == "__main__":
    main()
