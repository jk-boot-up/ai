"""Follows a question that no single note can answer."""

from net import NET, NOTES, QUESTIONS, along_the_threads, answer, complete, names, nearest, score

STEPS = ["one note", "two notes", "three notes", "four notes"]


def main() -> None:
    q, end = QUESTIONS[2][0]
    print("A question without an answer")
    print(f"  {len(NOTES)} notes, for example: {NOTES[0]}")
    print(f"  the question: {q}")

    print("\nTake what sounds similar")
    for n in nearest(q):
        print(f"  {n}")
    print(f"  the model says: {answer(q, nearest(q))}")

    print("\nTie a net")
    print(f"  names in the first two notes: {', '.join(sorted(names(NOTES[0])))} and {', '.join(sorted(names(NOTES[1])))}")
    print(f"  {len(NET.where)} names, and {len(NOTES)} notes between them")

    print("\nWalk along the threads")
    for i in range(1, 4):
        print(f"  after step {i}: {NET.walk(names(q), i)[-1]}")
    print(f"  the model says: {answer(q, along_the_threads(q))}")

    print("\nThe longer the way")
    print("  needs         similar: found, right   net: found, right")
    for k, name in enumerate(STEPS):
        print(f"  {name:<12}  {complete(nearest, k):>14} {score(nearest, k):>6}   {complete(along_the_threads, k):>10} {score(along_the_threads, k):>6}")
    print("  always out of 4")


if __name__ == "__main__":
    main()
