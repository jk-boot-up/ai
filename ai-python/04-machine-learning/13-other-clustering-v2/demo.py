"""Lets four ways of grouping compete on three landscapes, and shows that none of them always wins."""

import numpy as np
from islands import SHAPES, agreement, ways
from scipy.cluster.hierarchy import fcluster, linkage


def main() -> None:
    print("Three landscapes, four ways")
    names = list(ways(2))
    print(f"  {'':<18}" + "".join(f"{n:>13}" for n in names))
    results = {}
    for shape, make in SHAPES.items():
        X, truth = make(450, np.random.default_rng(0))
        results[shape] = {n: agreement(w(X), truth) for n, w in ways(truth.max() + 1).items()}
        print(f"  {shape:<18}" + "".join(f"{v:>13.2f}" for v in results[shape].values()))
    print("  1 is perfect, 0 is chance")

    X, truth = SHAPES["dense and thin"](450, np.random.default_rng(0))
    print("\nOne reach does not fit all")
    dbscan, hdbscan = (ways(3)[n](X) for n in ("DBSCAN", "HDBSCAN"))
    for name, found in (("DBSCAN", dbscan), ("HDBSCAN", hdbscan)):
        thin = found[truth == 2]
        print(f"  {name:<8} groups: {found.max() + 1}, alone in the thin village: {np.mean(thin == -1):.0%}")

    X, truth = SHAPES["a ring in a ring"](450, np.random.default_rng(0))
    print("\nThe rule for joining")
    for rule, name in (("single", "nearest points"), ("complete", "farthest points"), ("ward", "smallest spread")):
        print(f"  {name:<16} {agreement(fcluster(linkage(X, rule), 2, 'maxclust'), truth):.2f} for the rings")


if __name__ == "__main__":
    main()
