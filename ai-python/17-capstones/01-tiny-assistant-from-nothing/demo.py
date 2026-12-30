"""Follows a tiny assistant from its first letter to its first conversation."""

import torch
from assistant import NAMES, SHY, STRANGERS, Assistant, Tokeniser, chat, exam, lessons, library, read, tune, village


def main() -> None:
    torch.set_num_threads(2)
    world = village()
    text = library(world)
    tok = Tokeniser(text)
    print("A village and a library")
    print(f"  {len(NAMES)} people, {3 * len(NAMES)} facts, {len(text):,} letters to read")
    print(f"  {text[: text.index('.', 90) + 1]}")

    print("\nPieces")
    s = "The house of Greta is green."
    print(f"  {len(tok.pieces)} pieces, the first ones that were joined: {', '.join(repr(a + b) for a, b in tok.joined[:4])}")
    print(f"  {' | '.join(tok.split(s))}")

    m = Assistant(tok)
    before = m.go_on("Greta has a")
    h = read(m, text)
    print("\nReading")
    print(f"  {sum(p.numel() for p in m.parameters()):,} weights")
    print(f"  before: Greta has a {before[:40]}")
    print(f"  after:  Greta has a {m.go_on('Greta has a')[:40]}")
    print(f"  the error falls from {h[0]:.1f} to {sum(h[-20:]) / 20:.1f}")

    q = f"Which animal does {NAMES[0]} have?"
    print("\nA question")
    print(f"  {q} {m.go_on(q)[:60]}")

    tune(m, lessons(world), text)
    print("\nGood manners")
    print(f"  {q} {chat(m, q)}")
    print(f"  jobs and pets that came up in the lessons: {exam(m, world, NAMES[:8]):.0%} right")
    print(f"  jobs and pets that nobody had ever asked about: {exam(m, world, SHY):.0%} right")

    print("\nA conversation")
    for q in (f"What does {SHY[0]} do?", f"Which animal does {SHY[1]} have?", f"What pet does {STRANGERS[-1]} have?", "What is the job of Anna?"):
        print(f"  you: {q}")
        print(f"  me:  {chat(m, q)}")


if __name__ == "__main__":
    main()
