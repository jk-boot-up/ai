"""Follows three readers who go through the same sentence, each with their own question."""

import numpy as np
from readers import describe, many_heads, softmax, three_readers, weights

SENTENCE = "the old man throws the red ball"


def main() -> None:
    words = SENTENCE.split()
    X = describe(SENTENCE)
    Q, K = three_readers()
    V = np.eye(X.shape[1], Q.shape[1])
    print("One reader is not enough")
    print(f"  {SENTENCE}")
    one = softmax(np.array([2.0, 2.0, 2.0]))
    print(f"  one reader who wants three things at once gives each only {one[0]:.0%}")

    _, shares = many_heads(X, Q, K, V, np.eye(Q.shape[1]), 3)
    print("\nThree readers")
    for name, table in zip(("the word before", "the thing", "the action"), shares, strict=True):
        print(f"  {name:<16} " + ", ".join(f"{w} -> {words[int(row.argmax())]}" for w, row in zip(words, table, strict=True)))

    print("\nOne word, three views")
    i = words.index("red")
    for name, table in zip(("the word before", "the thing", "the action"), shares, strict=True):
        print(f"  red, {name:<16} " + " ".join(f"{p:>4.0%}" for p in table[i]))

    print("\nCut into parts")
    rng = np.random.default_rng(0)
    X2 = rng.normal(size=(7, 48))
    T = [rng.normal(size=(48, 48)) for _ in range(4)]
    for heads in (1, 4, 12):
        Y, s = many_heads(X2, *T, heads)
        print(f"  {heads:>2} heads of {48 // heads:>2} numbers: {s.shape[0]} tables of shares, result {Y.shape}, {sum(weights(48, heads).values()):,} weights")

    print("\nMix at the end")
    Y, _ = many_heads(X2, *T, 4)
    without, _ = many_heads(X2, *T[:3], np.eye(48), 4)
    print(f"  without the last table, the parts stay apart; with it, each number comes from all heads: {np.allclose(without @ T[3], Y)}")


if __name__ == "__main__":
    main()
