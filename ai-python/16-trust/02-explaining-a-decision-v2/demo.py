"""Follows the rent of a flat through fifteen columns, and finds one column too many."""

from lens import NOISE, Lens, by_floor, flats, orders


def main() -> None:
    t, rent = flats()
    new, true = flats(500, 1)
    m = Lens(t, rent)
    print("Too many orders")
    print(f"  4 columns: {orders(4)} orders, {len(t.columns)} columns: {orders(len(t.columns)):,}")

    i = int(new[(new["lift"] == 0) & (new["floor"] >= 6)].index[0])
    f = new.loc[i]
    print("\nOne flat")
    print(f"  {f['size']:.0f} square metres, floor {f['floor']:.0f} without a lift, {f['km to the centre']:.1f} km to the centre")
    print(f"  the average flat: {m.base:,.0f} euros")
    top = m.why(new, i)
    for c, s in top:
        print(f"  {c:<17} {s:>+5.0f}")
    said = float(m.model.predict(new.loc[[i]])[0])
    print(f"  everything else   {said - m.base - sum(s for _, s in top):>+5.0f}")
    print(f"  the model says: {said:,.0f} euros")

    print("\nWhat counts for everybody")
    a = m.for_everybody(new)
    for c, s in a.head(4).items():
        print(f"  {c}: moves the rent by {s:.0f} euros on average")
    print(f"  the eight columns without meaning, together: {a[NOISE].sum():.0f} euros")

    print("\nIt depends")
    for lift in (True, False):
        low, high = by_floor(m, new, lift)
        print(f"  {'with' if lift else 'without'} a lift: at the bottom {low:+.0f}, at the top {high:+.0f} euros")

    t, rent = flats(leak=True)
    test, true2 = flats(500, 1, leak=True)
    bad = Lens(t, rent)
    print("\nToo good to be true")
    print(f"  off by {m.off(new, true):.0f} euros before, and by only {bad.off(test, true2):.0f} with a new column")
    for c, s in bad.for_everybody(test).head(2).items():
        print(f"  {c}: moves the rent by {s:.0f} euros on average")


if __name__ == "__main__":
    main()
