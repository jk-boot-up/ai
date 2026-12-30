"""Follows a network on its way into a telephone, and into something much smaller."""

import tempfile
from pathlib import Path

from shrink import digits, exam, learn, network, on_a_phone, pack, round_off, weights


def kb(file: Path) -> str:
    return f"{file.stat().st_size / 1000:.1f} KB"


def main() -> None:
    x, y, tx, ty = digits()
    big = learn(network(64, 256, 128, 10), x, y)
    with tempfile.TemporaryDirectory() as folder:
        f = pack(big, Path(folder) / "big.onnx")
        print("A file for every device")
        print(f"  {weights(big):,} weights, {kb(f)}, {exam(f, tx, ty):.1%} of the digits are right")
        print(f"  the file gives the same answers as before: {'yes' if abs(exam(f, tx, ty) - float((big(tx).argmax(1) == ty).float().mean())) < 1e-6 else 'no'}")

        s = round_off(f, x)
        print("\nOne byte instead of four")
        print(f"  {kb(s)} instead of {kb(f)}, {exam(s, tx, ty):.1%} right")

        print("\nA small pupil")
        for hidden in (32, 8, 4):
            alone, taught = learn(network(64, hidden, 10), x, y), learn(network(64, hidden, 10), x, y, big)
            a, t = pack(alone, Path(folder) / f"a{hidden}.onnx"), pack(taught, Path(folder) / f"t{hidden}.onnx")
            print(f"  {weights(taught):>5,} weights: alone {exam(a, tx, ty):.1%}, with a teacher {exam(t, tx, ty):.1%}")

        t = round_off(Path(folder) / "t8.onnx", x)
        print("\nBoth together")
        print(f"  from {weights(big) * 4:,} bytes of weights to {weights(network(64, 8, 10)):,}, and {exam(t, tx, ty):.1%} right")

    print("\nA language model in a telephone")
    print("  3 GB are free, and 50 GB a second come out of the memory")
    for size, bits in ((1.7, 32), (1.7, 16), (1.7, 4), (4, 4), (8, 4), (70, 4)):
        g, fits, speed = on_a_phone(size, bits)
        print(f"  {size:>4} billion weights, {bits:>2} bits: {g:>4.1f} GB, " + (f"fits, at most {speed:.0f} words a second" if fits else "does not fit"))


if __name__ == "__main__":
    main()
