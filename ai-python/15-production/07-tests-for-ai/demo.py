"""Follows a change in the prompt that looked quite harmless."""

from gate import CASES, FRESH, VERSIONS, exam, gate, moved, read


def main() -> None:
    r = {v: exam(v) for v in VERSIONS}
    n = len(CASES)
    print("A prompt is a program")
    print(f"  {VERSIONS['old']}")
    print(f"  {CASES[2][0]} -> {', '.join(read(CASES[2][0], 'old')[0])}")

    print("\nTwelve letters with the right answer")
    print(f"  {n} letters, and {sum(m for _, _, m in CASES)} of them must never go wrong")
    print(f"  the old version: {r['old'].score} of {n}, {r['old'].read:,} pieces read")

    for title, v in (("A harmless change", "short"), ("A careful change", "careful"), ("With examples", "examples")):
        ok, why = gate(r["old"], r[v])
        better, worse = moved(r["old"], r[v])
        print(f"\n{title}")
        print(f"  the new version: {r[v].score} of {n}, {r[v].read:,} pieces read")
        print(f"  better in {len(better)}, worse in {len(worse)}")
        print(f"  the gate: {'come in' if ok else 'stop'}")
        for w in why:
            print(f"    {w}")

    print("\nLetters that nobody has seen")
    for v in ("old", "examples"):
        print(f"  {v}: {exam(v, FRESH).score} of {len(FRESH)}")
    for t, want, _ in FRESH:
        got = read(t, "examples")[0]
        if got != want:
            print(f"    {t} -> {', '.join(got)}, but should be {', '.join(want)}")
    print(f"  from now on, they belong to the exam: {len(CASES + FRESH)} letters")


if __name__ == "__main__":
    main()
