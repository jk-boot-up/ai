"""Follows a day at the counter of a library, where the same things are asked again and again."""

from memory import Memory, Model, Similar, alike, day, price, tidy, wrong


def main() -> None:
    questions = day()
    print("The same question again")
    print(f"  {len(questions):,} questions in one day, for example: {questions[0]}")
    m = Memory(Model())
    bad = wrong(m, questions)
    print(f"  remember them letter by letter: {m.model.calls} calls, {bad} wrong answers")

    print("\nWritten a little differently")
    print(f"  WHERE CAN I PARK and Where can i park? both become: {tidy('Where can i park?')}")
    m = Memory(Model(), tidy)
    bad = wrong(m, questions)
    print(f"  remember them tidied up: {m.model.calls} calls, {bad} wrong answers")

    print("\nMeant the same")
    print(f"  how can i extend a book, how do i extend a book: {alike('how can i extend a book', 'how do i extend a book'):.2f} alike")
    print(f"  how can i extend a book, how can i return a book: {alike('how can i extend a book', 'how can i return a book'):.2f} alike")
    print("  limit   calls   wrong answers")
    for limit in (0.9, 0.7, 0.5):
        m = Similar(Model(), limit)
        bad = wrong(m, questions)
        print(f"  {limit:>5}   {m.model.calls:>5}   {bad:>13}")

    print("\nAn answer can go off")
    for name, keep in (("kept for ever", None), ("kept for 50 questions", 50)):
        m = Memory(Model(), tidy, keep=keep)
        old = 0
        for i, q in enumerate(questions):
            if i == 500:
                m.model.hours = "nine to one"
            old += m.ask(q) == "hours: nine to six" and i >= 500
        print(f"  {name:<22} {m.model.calls:>3} calls, the old opening hours were given {old} times")

    print("\nThe same beginning")
    for name, r in (("paid in full each time", False), ("beginning remembered", True)):
        print(f"  {name:<24} {price(1000, 2000, 20, r):>9,.0f} words to pay for")


if __name__ == "__main__":
    main()
