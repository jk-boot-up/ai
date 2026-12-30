"""Follows two people who are looking for the best settings together."""

import tempfile
from pathlib import Path

from notebook import Notebook, bakery, good_enough, predict


def main() -> None:
    x, y = bakery()
    with tempfile.TemporaryDirectory() as folder:
        n = Notebook(Path(folder))
        for bends in (1, 3, 5, 12):
            for calm in (0.001, 0.1, 10.0):
                n.attempt(x, y, bends, calm, "Mia" if bends < 5 else "Tom")
        t = n.table()

        print("A notebook for two")
        print(f"  {len(t)} attempts, {(t['who'] == 'Mia').sum()} by Mia and {(t['who'] == 'Tom').sum()} by Tom")
        print(f"  all with the same data: {'yes' if t['data'].nunique() == 1 else 'no'}")

        print("\nThe best three")
        for _, r in t.head(3).iterrows():
            print(f"  {r['bends']:>2} bends, calm {r['calm']:<5}  off by {r['off']:.2f}, by {r['who']}")

        print("\nAsk the notebook")
        for q in ("metrics.off < 8.5", "params.bends = '12' and metrics.off < 8.5", "tags.who = 'Mia' and metrics.off > 12"):
            print(f"  {q}: {len(n.table(q))} attempts")

        g = good_enough(t)
        print("\nThe simplest one that is good enough")
        print(f"  the best is off by {t.iloc[0]['off']:.2f}, and its five exams differ by {t.iloc[0]['spread']:.2f}")
        print(f"  the choice: {g['bends']} bends, calm {g['calm']}, off by {g['off']:.2f}")

        print("\nOut of the cupboard")
        m = n.fetch(g["run_id"])
        print(f"  the model of this attempt has {len(m['weights'])} weights")
        print(f"  on a warm day, it says: {predict(m, 0.8):.0f} ice creams")


if __name__ == "__main__":
    main()
