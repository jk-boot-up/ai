"""Follows six questions through a help desk that writes a receipt for every step."""

from desk import QUESTIONS, Desk, by_step, cents, questions, receipt


def main() -> None:
    d = Desk()
    said = [d.answer(q) for q in QUESTIONS]
    spans = d.drawer.spans
    first = receipt(spans, next(s for s in spans if s.name == "question").context.trace_id)

    print("One question, four steps")
    print(f"  {QUESTIONS[0]} {said[0]}")
    for s in sorted(first, key=lambda s: s.start_time):
        print(f"  {'  ' if s.parent else ''}{s.name}")

    print("\nA common language")
    write = next(s for s in first if s.name == "write")
    for k, v in write.attributes.items():
        print(f"  {k} = {v}")
    print(f"  that makes {cents(write):.3f} cents")

    print("\nWho reads, and who writes")
    print("           read   written   cents")
    for name, (r, w, c) in by_step(spans).items():
        print(f"  {name:<6} {r:>6,}   {w:>7,}   {c:>5.3f}")

    print("\nThe most expensive question")
    for c, text, s in questions(spans)[:3]:
        print(f"  {c:.3f} cents: {text}")
        pages = next(x for x in receipt(spans, s.context.trace_id) if x.name == "search").attributes["pages"]
        print(f"    pages: {', '.join(pages)}")

    e, less = Desk(), []
    for q in QUESTIONS:
        less.append(e.answer(q, 1))
    print("\nOnly one page")
    a, b = sum(c for c, _, _ in questions(spans)), sum(c for c, _, _ in questions(e.drawer.spans))
    print(f"  two pages for each question: {a:.3f} cents, {sum(s.attributes['checked'] for _, _, s in questions(spans))} of {len(QUESTIONS)} answers confirmed")
    print(f"  one page for each question:  {b:.3f} cents, {sum(s.attributes['checked'] for _, _, s in questions(e.drawer.spans))} of {len(QUESTIONS)} answers confirmed")


    print("\nA check that says yes to everything")
    print(f"  {QUESTIONS[2]}")
    print(f"  with two pages: {said[2]}")
    print(f"  with one page:  {less[2]}")
    print("  the check said yes both times")

    print("\nNothing private")
    print(f"  asked:   {QUESTIONS[5]}")
    print(f"  written: {next(t for _, t, _ in questions(spans) if 'hidden' in t)}")


if __name__ == "__main__":
    main()
