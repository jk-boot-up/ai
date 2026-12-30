"""Follows two real programs that train one network together, and one of them disappears."""

import tempfile
from pathlib import Path

from crew import alone, apart, count_off, lesson, network, off, result, start, train

CREW = 2


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        start(count_off, CREW, folder)
        print("Two programs meet")
        for me in range(CREW):
            brought, total = Path(folder, f"count{me}").read_text().split()
            print(f"  program {'AB'[me]} brings {brought}, and afterwards it knows the sum: {total}")

        one = alone()
        start(train, CREW, folder, 60, None)
        a, b = result(folder, 0), result(folder, 1)
        print("\nTrain together")
        print(f"  {len(lesson()[0])} examples, {len(lesson()[0]) // CREW} for each program, {sum(p.numel() for p in one.parameters()):,} weights")
        print(f"  error before {off(network()):.3f}, after 60 rounds {off(a):.3f}")
        print(f"  both have the same weights: {'yes' if apart(a, b) == 0 else 'no'}")

        print("\nThe same as alone")
        print(f"  one program with all the examples: error {off(one):.3f}")
        print(f"  largest difference between the weights: {'less than a hundred-thousandth' if apart(one, a) < 1e-5 else f'{apart(one, a):.5f}'}")

    with tempfile.TemporaryDirectory() as folder:
        ok = start(train, CREW, folder, 60, 50)
        print("\nOne of them disappears")
        print(f"  program B is gone in round 50, and the others get through: {'yes' if ok else 'no'}")
        print(f"  what is left: {', '.join(sorted(p.name for p in Path(folder).iterdir()))}")

        start(train, CREW, folder, 60, None)
        print("\nGo on from the last save")
        print(f"  both begin again after round {Path(folder, 'began0').read_text()}")
        print(f"  error after 60 rounds: {off(result(folder)):.3f}")


if __name__ == "__main__":
    main()
