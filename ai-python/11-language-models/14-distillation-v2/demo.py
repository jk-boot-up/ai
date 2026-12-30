"""Follows a small writer who learns from a big one."""

import random

import torch
from pupil import NUMBER, WORDS, Writer, good, learn, rows, size, surprise, tale, write


def main() -> None:
    torch.set_num_threads(2)
    r = random.Random(0)
    book = [tale(r) for _ in range(3000)]
    x, c = rows(book)
    teacher = learn(Writer(), x, c, 500)
    print("A big writer")
    print(f"  {size(teacher):,} weights, has read 3,000 stories; {good(teacher)[0]:.0%} of its own are without a mistake")
    print(f"  {write(teacher, 1, 4)[0]}")

    print("\nWhat the teacher knows about the next word")
    start = "one day mia went to the"
    with torch.no_grad():
        p = teacher(torch.tensor([[NUMBER[w] for w in start.split()]]))[0, -1].softmax(0)
    print(f"  {start} ...: " + ", ".join(f"{WORDS[i]} {v:.0%}" for v, i in zip(*(t.tolist() for t in p.topk(5)), strict=True)))
    print("  in a book, there is only one of them")

    few, kw = 60, {"size": 32, "floors": 1}
    pupils = {"from the book": learn(Writer(**kw), x[:few], c[:few], 600), "from the teacher": learn(Writer(**kw), x[:few], c[:few], 600, teacher)}
    print("\nTwo small pupils with the same 60 stories")
    print(f"  each has {size(pupils['from the book']):,} weights, {size(teacher) / size(pupils['from the book']):.1f} times fewer than the teacher")
    marks = {k: good(n, book[:few]) for k, n in pupils.items()}
    for k, (fine, _) in marks.items():
        print(f"  learns {k:<17} {fine:>4.0%} of its stories are without a mistake")

    print("\nLearned by heart")
    for k, (_, new) in marks.items():
        print(f"  learns {k:<17} {new:>4.0%} are without a mistake, and not copied from the 60 stories")

    print("\nStories that nobody has read")
    nx, nc = rows([tale(random.Random(i)) for i in range(90_000, 90_200)])
    for k, n in {**pupils, "(the teacher)": teacher}.items():
        print(f"  {k:<17} surprise {surprise(n, nx, nc):.2f}")


if __name__ == "__main__":
    main()
