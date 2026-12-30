"""Follows a small model that would like to please people, but only knows their taste from hearsay."""

import torch
from taste import Model, answer, ask_people, look, please, read, rows, score, text, train_judge


def main() -> None:
    torch.set_num_threads(2)
    m = Model()
    read(m)
    print("It talks like everybody")
    for row in answer(m, ["3 + 4 ="] * 4, 3):
        print(f"  {' '.join(text(row))}")

    liked, other = ask_people(m, 3000)
    print("\nWhich one do you like better")
    for i in range(3):
        print(f"  {text(liked[i])[0]} liked: {text(liked[i])[1]:<28} not so much: {text(other[i])[1]}")

    judge = train_judge(m, liked[:-300], other[:-300], 300)
    with torch.no_grad():
        agrees = (score(judge, liked[-300:]) > score(judge, other[-300:])).float().mean()
    print("\nA judge learns their taste")
    print(f"  with 300 new pairs, it agrees with people in {agrees:.0%}")
    for a in ("hello it is 7 thanks", "it is 7", "um well it is 7", "hello it is 2 thanks"):
        with torch.no_grad():
            print(f"  3 + 4 = {a:<22} mark {score(judge, rows([('3 + 4 =', a)])[0]).item():>5.1f}")

    print("\nThe model wants good marks")
    _, happy, right = look(m, judge)
    print(f"  before: people's joy {happy:.2f}, right answers {right:.0%}")
    good = please(m, judge, 0.4, 60)
    _, happy, right = look(good, judge)
    print(f"  after:  people's joy {happy:.2f}, right answers {right:.0%}")
    for row in answer(good, ["3 + 4 =", "2 + 2 =", "0 + 9 ="], 3):
        print(f"  {' '.join(text(row))}")

    print("\nA judge can be fooled")
    poor = train_judge(m, liked[:40], other[:40], 100)
    for name, leash in (("with a leash", 0.5), ("without a leash", 0.0)):
        got = please(m, poor, leash, 60)
        mark, happy, right = look(got, poor)
        print(f"  {name:<16} mark {mark:>5.1f}, people's joy {happy:>5.2f}, right answers {right:>4.0%}: {text(answer(got, ['3 + 4 ='], 5)[0])[1]}")


if __name__ == "__main__":
    main()
