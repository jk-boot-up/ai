"""Follows a mailbox full of unwanted mail, and a filter that learns to clear it up."""

import random

from spam import SpamFilter, words

SPAM = ["win money now", "free money for you", "cheap pills buy now", "you win a free prize", "click now and win", "free pills cheap cheap", "money money money", "claim your free prize now"]
GOOD = ["lunch at noon", "the report is ready", "can you send the report", "see you at lunch", "meeting moved to noon", "your mother called", "the money for the trip", "are you free for lunch"]


def many(n: int, seed: int) -> list[tuple[str, bool]]:
    """Made-up mails: spam and good mail use the same words, but not equally often."""
    rng = random.Random(seed)
    common = ["the", "you", "for", "and", "is", "to", "now", "free", "money", "report"]
    chances = {True: [4, 6, 4, 4, 3, 4, 5, 5, 5, 1], False: [7, 5, 4, 5, 5, 6, 2, 1, 1, 4]}
    return [(" ".join(rng.choices(common, chances[spam], k=8)), spam) for spam in (rng.random() < 0.4 for _ in range(n))]


def main() -> None:
    f = SpamFilter()
    for mail in SPAM:
        f.learn(mail, True)
    for mail in GOOD:
        f.learn(mail, False)
    print("Counting words")
    for word in ("free", "money", "now", "lunch", "report"):
        print(f"  {word:<7} {f.counts[True][word]} times in spam, {f.counts[False][word]} times in good mail")

    print("\nWhat each word says")
    for word in ("prize", "free", "money", "you", "the", "lunch"):
        print(f"  {word:<7} {f.weight(word):+.1f}")

    print("\nA new mail")
    for mail in ("free prize for you", "lunch at noon for you", "free lunch"):
        parts = " ".join(f"{f.weight(w):+.1f}" for w in words(mail) if f.counts[True][w] or f.counts[False][w])
        print(f"  \"{mail}\": {parts}: spam with {f.chance(mail):.0%}")

    print("\nA word that was never seen")
    print(f"  without the extra count, \"prize\" in good mail has the chance {f.counts[False]['prize']}, and one word would decide everything")
    print(f"  with it: {f.chance_of_word('prize', False):.3f}, and all words still have a say")

    print("\nA larger mailbox")
    for n in (10, 100, 3000):
        big = SpamFilter()
        for mail, spam in many(n, 1):
            big.learn(mail, spam)
        test = many(2000, 2)
        print(f"  learned from {n:>5,} mails: {sum((big.chance(m) > 0.5) == s for m, s in test) / len(test):.0%} right")

    print("\nToo sure of itself")
    print(f"  \"win now\": {f.chance('win now'):.1%}")
    print(f"  \"win now win now win now\": {f.chance('win now win now win now'):.4%}")


if __name__ == "__main__":
    main()
