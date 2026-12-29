"""Follows a driver whose car does not start, and a program that knows what a mechanic knows."""

from mechanic import ADVICE, QUESTIONS, RULES, Mechanic, Rule, together

WINTER = {"Are the lamps dark?": True, "Do you hear only a click when you turn the key?": True, "Is it very cold outside?": True}


def talk(answers: dict[str, bool], rules: list[Rule] | None = None) -> None:
    def ask(question: str) -> bool:
        answer = answers.get(question, False)
        print(f"  {question} {'yes' if answer else 'no'}")
        return answer

    results = Mechanic(ask, rules or list(RULES)).diagnose()
    for cause, sure, why in results:
        print(f"  => {cause}, {sure:.0%} sure: {ADVICE.get(cause, 'ask a mechanic')}")
        for r in why:
            print(f"     because {' and '.join(r.signs)}")
    if not results:
        print("  => I do not know")


def main() -> None:
    print("What the mechanic knows")
    for r in RULES:
        print(f"  if {' and '.join(r.signs)}, then {r.cause} ({r.sure:.0%})")

    print("\nA cold morning")
    talk(WINTER)

    print("\nSeveral reasons make it surer")
    print(f"  80% and 50% together: {together(0.8, 0.5):.0%}, and with 60% more: {together(together(0.8, 0.5), 0.6):.0%}")

    print("\nAnother car")
    talk({"Does the engine turn, but not start?": True, "Does it smell of fuel?": True})

    print("\nSomething that nobody wrote down")
    talk({"Does the engine turn, but not start?": True})

    print("\nOne more rule")
    QUESTIONS["there is a marten in the garage"] = "Has a marten been seen near the car?"
    talk({"Does the engine turn, but not start?": True, "Has a marten been seen near the car?": True},
         [*RULES, Rule(("the engine turns", "there is a marten in the garage"), "a cable was bitten through", 0.6)])


if __name__ == "__main__":
    main()
