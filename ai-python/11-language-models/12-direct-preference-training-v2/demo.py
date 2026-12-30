"""Follows a small model that learns what people like, without asking a judge."""

import torch
from direct import Model, answer, ask_people, direct, look, read, rows, text, whole


def main() -> None:
    torch.set_num_threads(2)
    m = Model()
    read(m)
    liked, other = ask_people(m, 2300)
    print("Pairs of answers")
    for i in range(3):
        print(f"  {text(liked[i])[0]} liked: {text(liked[i])[1]:<28} not so much: {text(other[i])[1]}")

    new, history = direct(m, liked, other)
    print("\nWithout a judge")
    for name, net in (("before", m), ("after", new)):
        happy, right, away = look(net, m)
        print(f"  {name:<7} people's joy {happy:.2f}, right answers {right:.0%}, {away:.1f} away from the old model")
    for row in answer(new, ["3 + 4 =", "2 + 2 =", "0 + 9 ="], 3):
        print(f"  {' '.join(text(row))}")

    print("\nWhat has become likelier")
    for a in ("hello it is 7 thanks", "it is 7", "um it is 7", "it is 2"):
        x, _ = rows([("3 + 4 =", a)])
        with torch.no_grad():
            print(f"  3 + 4 = {a:<21} {whole(m, x).exp().item():>6.1%} -> {whole(new, x).exp().item():>6.1%}")

    print("\nHow many comparisons")
    for n in (50, 300, len(liked)):
        happy, right, _ = look(direct(m, liked[:n], other[:n])[0] if n < len(liked) else new, m)
        print(f"  {n:>5,} pairs: people's joy {happy:.2f}, right answers {right:.0%}")

    print("\nA loose and a tight leash")
    for leash in (0.03, 0.3, 3.0):
        happy, right, away = look(new if leash == 0.3 else direct(m, liked, other, leash)[0], m)
        print(f"  leash {leash:<4} people's joy {happy:.2f}, right answers {right:.0%}, {away:>4.1f} away from the old model")


if __name__ == "__main__":
    main()
