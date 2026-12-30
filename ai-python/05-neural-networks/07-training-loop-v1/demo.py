"""Follows a network through its school days, until it can read handwritten digits."""

import numpy as np
from training import Net, digits, handfuls, train


def main() -> None:
    X, y, X_watch, y_watch, X_exam, y_exam = digits()
    print("Three piles of digits")
    print(f"  {len(y):,} to learn from, {len(y_watch)} to watch the progress, {len(y_exam)} for the exam")

    net = Net()
    print("\nBefore school")
    p = net.forward(X_exam[:1])[1][0]
    print(f"  {sum(q.size for q in net.params):,} weights, {net.right(X_exam, y_exam):.0%} right, surprise {net.loss(X_exam, y_exam):.2f}")
    print(f"  its first answer for a {y_exam[0]}: at most {p.max():.0%} for any digit")

    print("\nOne handful")
    part = next(handfuls(len(y), 32, np.random.default_rng(0)))
    before = net.loss(X[part], y[part])
    for q, s in zip(net.params, net.backward(X[part], y[part]), strict=True):
        q -= 0.1 * s
    print(f"  32 digits, forwards, back, one small step: surprise {before:.2f} becomes {net.loss(X[part], y[part]):.2f}")

    net = Net()
    report = train(net, X, y, X_watch, y_watch, rounds=150)
    print("\nRound after round")
    for i in (1, 5, 20, len(report.known)):
        print(f"  round {i:>3}: surprise {report.known[i - 1]:.3f} on known digits, {report.watched[i - 1]:.3f} on watched ones")
    print(f"  stopped after {len(report.known)} rounds, and took the weights of round {report.best_round + 1}")

    print("\nThe exam")
    print(f"  {net.right(X_exam, y_exam):.1%} right")
    said = net.forward(X_exam)[1]
    wrong = np.flatnonzero(said.argmax(axis=1) != y_exam)
    for i in wrong[:3]:
        print(f"  a {y_exam[i]} was read as a {said[i].argmax()}, with {said[i].max():.0%}")

    print("\nToo few examples")
    for n in (50, 200, 1197):
        small = Net()
        train(small, X[:n], y[:n], X_watch, y_watch, rounds=150)
        print(f"  {n:>5,} digits to learn from: {small.right(X_exam, y_exam):.0%} right")


if __name__ == "__main__":
    main()
