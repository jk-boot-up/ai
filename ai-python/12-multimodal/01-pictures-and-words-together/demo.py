"""Follows an album without a single label, in which one can still search."""

import torch
from album import COLOURS, SECRET, SHAPES, Map, album, hits, learn, search, sort_into


def main() -> None:
    torch.set_num_threads(2)
    pictures, facts = album(3000)
    new, what = album(400, 1)
    print("An album without labels")
    print(f"  {len(pictures):,} photos with sentences for learning, and {len(new)} new ones without any")
    print(f"  one of the sentences: the {facts[0][1]} is {facts[0][0]}")

    m = Map()
    before = hits(m, new, what)
    history = learn(m, pictures, facts)
    print("\nWho belongs to whom")
    print(f"  the loss falls from {history[0]:.1f} to {sum(history[-20:]) / 20:.1f}")
    print(f"  search the new photos: of the first five, {before:.0%} fit before, and {hits(m, new, what):.0%} after")

    print("\nSearch with a sentence")
    for q in ("a red ball on the left", "there is something yellow", "a white box"):
        print(f"  {q:<25} -> " + ", ".join(f"{' '.join(what[i])}" for i, _ in search(m, new, q, 3)))

    print("\nNever seen together")
    secret, sf = album(300, 2, secret=True)
    all_, af = torch.cat([new, secret]), what + sf
    c, s = "blue", "ball"
    print(f"  a {c} {s} never occurred in the training: " + ", ".join(" ".join(af[i]) for i, _ in search(m, all_, f"a photo of a {c} {s}", 3)))
    right = [af[i][:2] == cs for cs in sorted(SECRET) for i, _ in search(m, all_, f"a photo of a {cs[0]} {cs[1]}")]
    print(f"  for all five secret combinations: {sum(right) / len(right):.0%} of the first five fit")

    print("\nDrawers made of words")
    for name, labels, k in (("shapes", SHAPES, 1), ("colours", list(COLOURS), 0)):
        got = sort_into(m, new, [f"a photo of a {w}" if k else f"there is something {w}" for w in labels])
        print(f"  {name:<8} {sum(labels[i] == f[k] for i, f in zip(got.tolist(), what, strict=True)) / len(what):.0%} in the right drawer, without any training for it")


if __name__ == "__main__":
    main()
