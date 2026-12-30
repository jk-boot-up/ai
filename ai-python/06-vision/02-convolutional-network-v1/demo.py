"""Follows two readers of digits. One learns windows, and the other looks at every point by itself."""

import numpy as np
from network import Net, moved_digits, with_windows, without_windows


def show(net: Net, x: np.ndarray) -> list[str]:
    out, names = x[None, None], []
    for la in net.layers:
        out = la.forward(out)
        names.append(f"{type(la).__name__.lower()} {' x '.join(str(s) for s in out.shape[1:])}")
    return names


def main() -> None:
    X, y, X_new, y_new = moved_digits()
    print("Digits anywhere on the sheet")
    print(f"  {len(y):,} to learn from, {len(y_new)} for the exam, sheets of {X.shape[1]} x {X.shape[2]}")
    for row in X[0]:
        print("  " + "".join(" .:oO@"[int(v * 5)] * 2 for v in row))
    print(f"  this is a {y[0]}")

    net, plain = with_windows(), without_windows()
    print("\nThe way through the network")
    print("  sheet 1 x 14 x 14 -> " + " -> ".join(show(net, X[0])))

    print("\nWeights")
    print(f"  with windows {net.weights():,}, without {plain.weights():,}")

    print("\nBoth learn")
    for name, n in (("without windows", plain), ("with windows", net)):
        h = n.fit(X, y)
        print(f"  {name:<16} surprise {h[0]:.2f} -> {h[-1]:.2f}, known {n.right(X, y):.1%}, new {n.right(X_new, y_new):.1%}")

    print("\nMove a digit by one point")
    moved = np.roll(X_new, 1, axis=2)
    ok = X_new[:, :, -1].max(axis=1) == 0
    for name, n in (("without windows", plain), ("with windows", net)):
        same = n.forward(X_new[ok]).argmax(axis=1) == n.forward(moved[ok]).argmax(axis=1)
        print(f"  {name:<16} says the same as before for {same.mean():.0%}")


if __name__ == "__main__":
    main()
