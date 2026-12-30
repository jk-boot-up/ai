"""Follows a model that knows a lot, but does not know what a question is."""

import copy

import torch
from answer import ASKS, NAMES, WHO, Model, books, go_on, lessons, read, right, teach


def main() -> None:
    torch.set_num_threads(2)
    texts = books(1500)
    print("It reads about people")
    print(f"  {texts[0]}")
    m = Model()
    read(m, texts)
    knows = sum(go_on(m, s.format(n=n), 1) == WHO[n][k] for n in NAMES for k, s in (("pet", "{n} has a"), ("city", "{n} lives in"), ("job", "{n} works as a")))
    print(f"  afterwards it finishes {knows} of {3 * len(NAMES)} sentences about them correctly")

    print("\nIt does not answer")
    q = ASKS["pet"].format(n="mia")
    print(f"  {q} {go_on(m, q)}")
    print(f"  right answers: {right(m, NAMES):.0%}")

    print("\nTeach it what a question is")
    known, new = NAMES[:10], NAMES[10:]
    pairs = lessons(known)
    print(f"  {len(pairs)} examples about {len(known)} people, such as: {pairs[1][0]} {pairs[1][1].replace(' <end>', '')}")
    before = copy.deepcopy(m)
    teach(m, pairs, texts)
    print(f"  {q} {go_on(m, q)}")

    print("\nPeople it was never asked about")
    print(f"  in the lessons: {right(m, known):.0%} right, never in the lessons: {right(m, new):.0%} right")
    print(f"  {ASKS['city'].format(n=new[0])} {go_on(m, ASKS['city'].format(n=new[0]))}   (really: {WHO[new[0]]['city']})")

    print("\nLessons without reading before")
    fresh = Model(seed=1)
    teach(fresh, pairs, ["mia has a dog . " * 6], 200, 0.003)
    print(f"  in the lessons: {right(fresh, known):.0%} right, never in the lessons: {right(fresh, new):.0%} right")

    print("\nHow many lessons")
    for n in (1, 3, 10):
        s = copy.deepcopy(before)
        teach(s, lessons(NAMES[:n]), texts)
        print(f"  {3 * n:>2} examples: {right(s, new):.0%} right about the others")


if __name__ == "__main__":
    main()
