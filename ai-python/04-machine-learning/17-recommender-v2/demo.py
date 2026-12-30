"""Follows a shop that shows ten suggestions to everybody, and only knows who has bought what."""

import numpy as np
from films import best, bought_together, hidden_tastes, hide_one, hit_rate, popular, shop


def main() -> None:
    table = shop()
    print("Who has bought what")
    print(f"  {table.shape[0]:,} people, {table.shape[1]} things, {table.nnz:,} purchases: {table.nnz / np.prod(table.shape):.1%} of the table is filled")
    print(f"  as a full table {np.prod(table.shape) * 8 / 1e6:.1f} MB, sparse {(table.data.nbytes + table.indices.nbytes + table.indptr.nbytes) / 1e6:.1f} MB")

    rest, who, what = hide_one(table)
    print("\nHide one thing and look for it")
    print(f"  one thing is hidden for {len(who):,} people; does it show up among ten suggestions?")
    ways = {"what is popular": popular, "bought together": bought_together, "hidden tastes": hidden_tastes}
    lists = {}
    for name, way in ways.items():
        lists[name] = best(way(rest), rest)
        print(f"  {name:<16} {hit_rate(lists[name], who, what):.0%}")
    print(f"  pure chance      {10 / table.shape[1]:.0%}")

    print("\nDoes everybody see the same")
    for name, suggested in lists.items():
        print(f"  {name:<16} {len(np.unique(suggested))} of {table.shape[1]} things are ever shown")

    print("\nHow many hidden tastes")
    for size in (2, 5, 10, 20, 80):
        print(f"  {size:>2}: {hit_rate(best(hidden_tastes(rest, size), rest), who, what):.0%}")

    print("\nSomebody new")
    newcomer = np.zeros(table.shape[1])
    print(f"  without any purchase, all hidden tastes are {np.abs(newcomer).sum():.0f}: only the popular things are left")
    print(f"  so the newcomer sees {', '.join(str(v) for v in best(popular(rest), rest * 0)[0][:5])} and so on")


if __name__ == "__main__":
    main()
