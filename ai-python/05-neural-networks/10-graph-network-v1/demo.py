"""Follows a new teacher who guesses the interests of 150 pupils from their friendships."""

import numpy as np
from friends import INTERESTS, GraphNet, ask_a_few, listening, school, spread


def main() -> None:
    A, X, y = school()
    print("A school with 150 pupils")
    same = sum(A[i, j] for i in range(len(y)) for j in range(i) if y[i] == y[j]) / (A.sum() / 2)
    print(f"  {int(A.sum() / 2)} friendships, {A.sum(axis=1).mean():.1f} friends each; {same:.0%} are between pupils with the same interest")
    known = ask_a_few(y)
    print(f"  the teacher has asked {known.sum()} pupils: {known.sum() // 3} each for {', '.join(INTERESTS)}")

    print("\nListen to your friends")
    small = np.array([[0, 1, 1, 0], [1, 0, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]], float)
    S = listening(small)
    print(f"  Ann has two friends; she hears herself with {S[0, 0]:.2f}, Ben with {S[0, 1]:.2f} and Cem with {S[0, 2]:.2f}")

    print("\nWith and without friends")
    results = {"only the hints": [], "with friends": []}
    for seed in range(10):
        A, X, y = school(seed=seed)
        known = ask_a_few(y, seed=seed)
        for name, table in (("only the hints", np.eye(len(y))), ("with friends", listening(A))):
            net = GraphNet(table, seed=seed).fit(X, y, known)
            results[name].append(np.mean(net.forward(X).argmax(axis=1)[~known] == y[~known]))
    for name, r in results.items():
        print(f"  {name:<15} {np.mean(r):.0%} of the other pupils guessed right")

    print("\nWhat if friendships say nothing")
    r = []
    for seed in range(10):
        A, X, y = school(near=0.032, far=0.032, seed=seed)
        known = ask_a_few(y, seed=seed)
        r.append(np.mean(GraphNet(listening(A), seed=seed).fit(X, y, known).forward(X).argmax(axis=1)[~known] == y[~known]))
    print(f"  friends chosen by chance: {np.mean(r):.0%} right")

    print("\nListen too often")
    A, X, y = school()
    for times in (1, 2, 5, 50):
        print(f"  after listening {times:>2} times: {spread(X, listening(A), times):.0%} of the differences are left")


if __name__ == "__main__":
    main()
