"""Follows exact numbers onto a ladder with fewer and fewer rungs."""

import numpy as np
from small import Reader, back, ladder, memory, pack, unpack


def main() -> None:
    w = np.array([[0.82, -0.31, 0.07, -1.20, 0.55]])
    print("A ladder for numbers")
    print("  exact    " + " ".join(f"{v:>6.2f}" for v in w[0]))
    for bits in (8, 4, 2):
        q, step = ladder(w, bits)
        print(f"  {bits} bits   " + " ".join(f"{v:>6.2f}" for v in back(q, step)[0]) + f"   rungs {q[0].tolist()}, {step[0, 0]:.3f} apart")

    net = Reader()
    n = net.U.size + net.V.size
    print("\nA model on the ladder")
    print(f"  32 bits: {memory(n, 32):>6,} bytes, {net.right():.1%} right")
    for bits in (8, 4, 3, 2):
        print(f"  {bits:>2} bits: {memory(n, bits):>6,} bytes, {net.coarse(bits):.1%} right")

    print("\nOne row spoils everything")
    U = net.U.copy()
    U[:, 5] *= 40
    V = net.V.copy()
    V[5] /= 40                                           # the same network, only written differently
    for name, each in (("one ladder for the whole table", False), ("a ladder for each row", True)):
        got = net.right(back(*ladder(U.T, 4, each)).T, V)
        print(f"  {name:<31} {got:.1%} right with 4 bits")
    print(f"  exact, it is still {net.right(U, V):.1%}")

    print("\nCalculate with whole numbers")
    print(f"  everything with whole numbers from -127 to 127: {net.whole_numbers():.1%} right")

    print("\nTwo in one byte")
    q, _ = ladder(net.U.T, 4)
    p = pack(q)
    print(f"  {q.size:,} numbers in {p.nbytes:,} bytes, and nothing is lost: {(unpack(p, q.shape) == q).all()}")

    print("\nLarge models")
    for name, many in (("7 billion weights", 7e9), ("70 billion weights", 70e9)):
        print(f"  {name:<19} 16 bits: {many * 2 / 1e9:>5.0f} GB, 8 bits: {many / 1e9:>4.0f} GB, 4 bits: {many / 2e9:>5.1f} GB")


if __name__ == "__main__":
    main()
