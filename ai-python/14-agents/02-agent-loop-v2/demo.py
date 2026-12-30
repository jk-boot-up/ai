"""Follows a real model through its first day in a shop."""

from clerk import SHOP, TASKS, details, exam, find, only_talks, right, work


def show(i: int) -> None:
    answer, log = work(TASKS[i][0])
    print(f"  {TASKS[i][0]}")
    for thought, name, value, result in log:
        print(f"    thinks: {' '.join(thought.split())}")
        print(f"    {name} {value} -> {result}")
    print(f"    answer: {answer or 'none'}")


def main() -> None:
    print("The first day")
    print(f"  {len(SHOP)} articles, and four tools: find, details, calculate, answer")
    print(f"  {len(TASKS)} customers with questions")

    talk = [only_talks(t) for t, _ in TASKS]
    print("\nOnly talking")
    print(f"  {TASKS[2][0]}")
    print(f"    {talk[2]}")
    print(f"  only talked, without using a tool: {sum(t is not None for t in talk)} of {len(TASKS)} times")

    print("\nThink, act, look")
    show(2)

    print("\nA longer way")
    show(4)

    print("\nLearn from mistakes")
    print(f"  details lamp -> {details('lamp')}")
    print(f"  find something bright -> {find('something bright')}")

    print("\nHow long may it work")
    for most in (3, 5, 7, 9, 12):
        n, used = exam(most)
        print(f"  at most {most} rounds: {n} of {len(TASKS)} solved, {used:.1f} tools on average")

    print("\nWhere it goes wrong")
    for t, want in TASKS:
        a, log = work(t)
        if not right(a, want):
            print(f"  {t}")
            for _, name, value, result in log:
                print(f"    {name} {value} -> {result}")
            print(f"    answer: {' '.join(a.split()) or 'none'}")


if __name__ == "__main__":
    main()
