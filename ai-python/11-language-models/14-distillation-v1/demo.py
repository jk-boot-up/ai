"""Follows a small pupil who learns from a big teacher to read digits."""

import numpy as np
from pupil import Net, hard, learn, pictures, right, softmax


def main() -> None:
    x, y, tx, ty = pictures()
    teacher = learn(Net(256), x, hard(y), steps=2000)
    print("A big teacher")
    print(f"  {teacher.size():,} weights, {right(teacher, tx, ty):.1%} right in the exam")

    z = teacher.forward(tx)
    order = np.sort(softmax(z), 1)
    i = int(np.flatnonzero((z.argmax(1) == ty) & (order[:, -2] > 0.02) & (order[:, -1] > 0.6))[0])
    print("\nWhat the teacher really thinks")
    print(f"  the right answer is {ty[i]}")
    for warmth in (1, 4):
        p = softmax(z[i : i + 1], warmth)[0]
        best = p.argsort()[::-1][:4]
        print(f"  warmth {warmth}: " + ", ".join(f"{k}: {p[k]:.0%}" for k in best))

    print("\nA small pupil with few answers")
    few = 60
    soft = softmax(teacher.forward(x), 4)
    marks = {"only the answers of 60 pictures": [], "the thoughts of the teacher about the same 60": [], "the thoughts of the teacher about 1,300 pictures": []}
    for s in range(5):
        got = (learn(Net(12, s), x[:few], hard(y[:few]), seed=s), learn(Net(12, s), x[:few], soft[:few], 4, seed=s), learn(Net(12, s), x, soft, 4, seed=s))
        for m, n in zip(marks.values(), got, strict=True):
            m.append(right(n, tx, ty))
    print(f"  the pupil has {Net(12).size()} weights, {teacher.size() / Net(12).size():.0f} times fewer than the teacher")
    for name, m in marks.items():
        print(f"  {name:<48} {np.mean(m):.1%} right")

    print("\nHow small can the pupil be")
    for n in (3, 6, 12, 24):
        p = learn(Net(n), x, soft, 4)
        print(f"  {p.size():>5,} weights: {right(p, tx, ty):.1%} right, the same answer as the teacher in {(p.forward(tx).argmax(1) == z.argmax(1)).mean():.1%}")

    print("\nEven if one digit is missing")
    no = y != 3
    for name, want, warmth in (("with answers", hard(y), 1), ("with the thoughts of the teacher", soft, 4)):
        p = learn(Net(12), x[no], want[no], warmth)
        print(f"  never seen a 3, {name:<34} {right(p, tx[ty == 3], ty[ty == 3]):>4.0%} of the threes recognised")


if __name__ == "__main__":
    main()
