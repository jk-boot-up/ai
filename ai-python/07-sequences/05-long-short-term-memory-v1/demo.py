"""Follows a diary keeper who has to remember one important day through many days of chatter."""

import numpy as np
from diary import Diary, Plain, learn, notes


def main() -> None:
    X, y = notes(4, 5, 0)
    print("One important day")
    print(f"  said each day: {X[0, :, 0].astype(int).tolist()}, important: {X[0, :, 1].astype(int).tolist()}")
    print(f"  the question at the end: what was said on the first day? {'+1' if y[0] else '-1'}")

    print("\nHow long do they remember")
    print("  days of chatter " + "".join(f"{g:>7}" for g in (5, 20, 60)))
    kept = {}
    for name, kind in (("plain memory", Plain), ("diary with doors", Diary)):
        marks = []
        for gap in (5, 20, 60):
            net = kept[name] = kind()
            marks.append(learn(net, gap))
        print(f"  {name:<16}" + "".join(f"{m:>7.0%}" for m in marks))

    print(f"  the diary, if its keep door is only half open at the start: {learn(Diary(open_at_first=0), 60):.0%} after 60 days")

    print("\nWhy: the blame on its way back")
    X, y = notes(50, 60, 1)
    for name, net in (("plain memory", Plain()), ("diary with doors", Diary())):
        _, arrived = net.slopes(X, y)
        print(f"  {name:<17} for each 1 at the end, {arrived[0] / arrived[-1]:.5f} arrive at the first day")

    print("\nLook at the doors")
    net = kept["diary with doors"]
    X, _ = notes(200, 60, 2)
    net.read(X)
    writes = [k[2].mean() for k in net.kept]
    keeps = [k[1].mean() for k in net.kept]
    print(f"  the write door is open {writes[0]:.0%} on the important day, and {np.mean(writes[1:]):.0%} on the others")
    print(f"  the keep door is open {np.mean(keeps[1:]):.0%} on the days of chatter")

    print("\nHow much is kept")
    for door in (0.5, 0.9, 0.99, 1.0):
        print(f"  a keep door that is open {door:.0%}: after 60 days {door**60:.1%} are left")


if __name__ == "__main__":
    main()
