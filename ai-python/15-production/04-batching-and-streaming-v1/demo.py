"""Follows two hundred visitors who all want to talk to the same model."""

from counter import full_bus, moving_stairs, one_by_one, report, visitors


def main() -> None:
    line = visitors()
    print("Two hundred visitors")
    print(f"  {len(line)} questions in {line[-1].came / 1000:.0f} seconds, the answers have between {min(v.words for v in line)} and {max(v.words for v in line)} words")

    a = report(one_by_one(visitors()))
    print("\nOne after the other")
    print(f"  {a['speed']:.0f} words a second, the first word comes after {a['first']:.0f} seconds")

    b = report(full_bus(visitors()))
    print("\nThe bus")
    print(f"  {b['speed']:.0f} words a second, the first word comes after {b['first']:.1f} seconds")

    c = report(moving_stairs(visitors()))
    print("\nThe moving stairs")
    print(f"  {c['speed']:.0f} words a second, the first word comes after {c['first']:.2f} seconds")

    print("\nWord by word")
    print(f"  without streaming, a visitor waits {c['last']:.1f} seconds, and sees nothing until then")
    print(f"  with streaming, the first word is there after {c['first']:.2f} seconds")

    print("\nWhen too many come")
    print("  visitors a second   first word   for the unlucky")
    for n in (4, 8, 12, 16):
        r = report(moving_stairs(visitors(600, n)))
        print(f"  {n:>17}   {r['first']:>8.2f} s   {r['unlucky']:>13.2f} s")


if __name__ == "__main__":
    main()
