"""Follows a large newspaper office with thousands of articles and many typing mistakes."""

import random

import numpy as np
from articles import newspaper, pairs, sorter, strongest_words, topics, typos


def main() -> None:
    texts, kinds = newspaper(600, 0)
    new, new_kinds = newspaper(300, 1)
    print("A table full of nothing")
    model = sorter().fit(texts, kinds)
    table = model[0].transform(texts)
    print(f"  {table.shape[0]} articles, {table.shape[1]} different words; {1 - table.nnz / np.prod(table.shape):.0%} of the table is empty")

    print("\nWhich page")
    print(f"  {model.score(new, new_kinds):.1%} of the new articles on the right page")
    for kind, w in strongest_words(model).items():
        print(f"  {kind:<8} {', '.join(w)}")

    print("\nTyping mistakes")
    r = random.Random(0)
    messy = [typos(t, r) for t in new]
    print(f"  {messy[0]}")
    pieces = sorter(pieces=True).fit(texts, kinds)
    for name, m in (("whole words", model), ("pieces of words", pieces)):
        print(f"  {name:<16} clean {m.score(new, new_kinds):.1%}, with mistakes {m.score(messy, new_kinds):.1%}; {len(m[0].vocabulary_):,} columns")

    print("\nA little of the order")
    for t in ("the bank lost the fans won", "the fans lost the bank won"):
        print(f"  {', '.join(pairs(t))}")

    print("\nTopics without a teacher")
    t = topics(texts)
    same = t @ t.T
    y = np.array(kinds)
    equal = y[:, None] == y[None]
    print(f"  {table.shape[1]} columns become {t.shape[1]}; alike within a page {same[equal].mean():.2f}, between pages {same[~equal].mean():.2f}")


if __name__ == "__main__":
    main()
