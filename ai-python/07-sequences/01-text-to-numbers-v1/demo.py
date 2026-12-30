"""Follows an editor who gets new articles and must know which page they belong on."""

from articles import ARTICLES, NEW, Counter2D, alike, guess, words


def main() -> None:
    table = Counter2D([t for _, t in ARTICLES])
    print("The desk of the editor")
    print(f"  {len(ARTICLES)} old articles about sport, weather and money, with {len(table.vocabulary)} different words")

    text = NEW[0][1]
    print("\nCut and count")
    print(f"  {text}")
    print("  " + ", ".join(f"{w} {n:.0f}" for w, n in sorted(table.count(text).items(), key=lambda p: (-p[1], p[0]))))
    unknown = [w for w in words(text) if w not in table.vocabulary]
    print(f"  never seen before: {', '.join(unknown)}")

    print("\nLoud and quiet words")
    for w in ("the", "final", "goal", "striker"):
        print(f"  {w:<8} in {table.in_how_many[w]:>2} of {table.texts} articles, loudness {table.loudness(w):.2f}")

    print("\nHow much are they alike")
    a, b, c = (ARTICLES[i][1] for i in (0, 4, 7))
    for x, y, name in ((a, b, "final and final"), (a, c, "final and storm")):
        print(f"  {name}: counted {alike(table.count(x), table.count(y)):.2f}, weighed {alike(table.weigh(x), table.weigh(y)):.2f}")

    print("\nWhich page")
    for weighed in (False, True):
        hits = [guess(t, table, ARTICLES, weighed)[0] == kind for kind, t in NEW]
        print(f"  {'weighed' if weighed else 'only counted':<13} {sum(hits)} of {len(NEW)} new articles on the right page")
    kind, near = guess(NEW[2][1], table, ARTICLES)
    print(f"  \"{NEW[2][1]}\" -> {kind}")
    print(f"  most alike ({near[0][0]:.2f}): {near[0][1]}")

    print("\nWhat gets lost")
    x, y = "the bank lost and the fans won", "the fans lost and the bank won"
    print(f"  \"{x}\" and \"{y}\": {alike(table.weigh(x), table.weigh(y)):.2f}")
    x, y = "warm sun", "sunny heat"
    print(f"  \"{x}\" and \"{y}\": {alike(table.weigh(x), table.weigh(y)):.2f}")


if __name__ == "__main__":
    main()
