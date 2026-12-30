"""Follows ten questions to a model that cannot calculate, and does not know what day it is."""

from desk import QUESTIONS, TOOLS, alone, exam, find_call, with_tools


def main() -> None:
    print("Alone")
    for i in (0, 7):
        print(f"  {QUESTIONS[i][0]} {alone(QUESTIONS[i][0])}")
        print(f"    the truth: {QUESTIONS[i][1]}")
    a = exam(alone)
    print(f"  right: {sum(a[:5])} of 5 calculations, {sum(a[5:])} of 5 dates")

    print("\nA line for the tool")
    answer, log = with_tools(QUESTIONS[0][0])
    print(f"  {QUESTIONS[0][0]}")
    for line in log:
        print(f"  {line}")
    print(f"  {answer}")

    print("\nThe calendar")
    answer, log = with_tools(QUESTIONS[7][0])
    print(f"  {QUESTIONS[7][0]}")
    for line in log:
        print(f"  {line}")
    print(f"  {answer}")

    print("\nTen questions")
    b = exam(lambda q: with_tools(q)[0])
    print(f"  alone:      {sum(a)} of {len(a)}")
    print(f"  with tools: {sum(b)} of {len(b)}, namely {sum(b[:5])} of 5 calculations and {sum(b[5:])} of 5 dates")
    for (q, _want), ok in zip(QUESTIONS, b, strict=True):
        if not ok:
            said, log = with_tools(q)
            print(f"    wrong: {q} {' / '.join([*log, said])}")

    print("\nDo not trust the line")
    print(f"  found in a chat: {find_call('The weather is nice.')}")
    for name, given in (("CALCULATOR", "3 +"), ("CALCULATOR", "delete('all my files')"), ("CALENDAR", "next Friday")):
        print(f"  {name}: {given} -> {TOOLS[name](given)}")


if __name__ == "__main__":
    main()
