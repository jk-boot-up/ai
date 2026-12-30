"""Follows a good result that nobody could repeat, and a notebook that helps."""

import tempfile
from pathlib import Path

from notebook import Notebook, bakery, by_setting, different, fingerprint


def main() -> None:
    x, y = bakery()
    with tempfile.TemporaryDirectory() as folder:
        book = Notebook(Path(folder) / "runs.jsonl")
        for bends in (1, 3, 5, 12):
            for calm in (0.001, 1.0):
                for seed in range(5):
                    book.run(x, y, bends=bends, calm=calm, seed=seed)
        runs, best = book.read(), book.best()[0]
        print("Which settings were that")
        print(f"  {len(runs)} attempts in one afternoon, and one of them was only {best['off']:.2f} off")

        print("\nThe notebook writes by itself")
        print(f"  {book.file.read_text().splitlines()[0]}")

        print("\nAsk the notebook")
        for e in book.best(3):
            s = e["settings"]
            print(f"  run {e['run']:>2}: {e['off']:.2f} off, bends {s['bends']}, calm {s['calm']}, seed {s['seed']}")
        print(f"  the first two differ in: {', '.join(different(*book.best(2)))}")

        print("\nDo it again")
        same, off = book.again(best["run"], x, y)
        print(f"  the same data: {'yes' if same else 'no'}, off by {off:.2f}, exactly as before: {'yes' if off == best['off'] else 'no'}")
        z = y.copy()
        z[7] += 100
        same, off = book.again(best["run"], x, z)
        print(f"  somebody corrected one number: {fingerprint(x, y)} is now {fingerprint(x, z)}")
        print(f"  the same data: {'yes' if same else 'no'}, off by {off:.2f}")

        print("\nSkill or luck")
        print("  bends   on average   best    worst")
        for bends, (mean, low, high) in by_setting(runs, "bends").items():
            print(f"  {bends:>5}   {mean:>10.2f}   {low:>5.2f}   {high:>5.2f}")


if __name__ == "__main__":
    main()
