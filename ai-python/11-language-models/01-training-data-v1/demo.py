"""Follows ten web pages through a washing line."""

from clean import EXAM, PAGES, alike, clean, text_of


def main() -> None:
    print("A pile of web pages")
    print(f"  {len(PAGES)} pages, {sum(map(len, PAGES.values())):,} letters; one of them begins with")
    print(f"  {PAGES['bread'][:70]} ...")

    print("\nTake the text out")
    print(f"  {text_of(PAGES['bread'])[:64]} ...")

    good, away = clean(PAGES, [EXAM])
    print("\nWhat is thrown away")
    for name, why in away.items():
        print(f"  {name:<11} {why}")

    print("\nTwice the same")
    a, b = text_of(PAGES["bread"]), text_of(PAGES["bread copy"])
    print(f"  the two pages about bread are not equal: {a != b}; they share {alike(a, b):.0%} of their word groups")
    print(f"  bread and bicycle share {alike(a, text_of(PAGES['bicycle'])):.0%}")

    print("\nBlack out private things")
    print(f"  ... {good['forum'][-78:]}")

    print("\nWhat is left")
    print(f"  {len(good)} of {len(PAGES)} pages: {', '.join(good)}; {sum(map(len, good.values())):,} letters, {sum(map(len, good.values())) / sum(map(len, PAGES.values())):.0%} of the pile")


if __name__ == "__main__":
    main()
