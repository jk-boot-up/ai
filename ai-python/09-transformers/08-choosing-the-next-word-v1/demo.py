"""Follows a cook who has to decide what else goes into the soup."""

import random
from collections import Counter

from choose import SOUP, chances, draw, not_again, only_best, only_likely, safest, several_drafts, step_by_step


def main() -> None:
    print("Into the soup, I put some ...")
    print("  " + ", ".join(f"{w} {p:.1%}" for w, p in chances(SOUP).items()))

    print("\nAlways the safest word")
    print(f"  {', '.join(safest(SOUP) for _ in range(6))}")

    print("\nCold and warm")
    for warmth in (0.3, 1.0, 3.0):
        c = chances(SOUP, warmth)
        n = Counter(draw(SOUP, random.Random(i), warmth) for i in range(1000))
        print(f"  warmth {warmth}: salt {c['salt']:.0%}, honey {c['honey']:.1%}, shoes {c['shoes']:.1%}; of 1,000 soups, {n['sand'] + n['shoes'] + n['clouds']} cannot be eaten")

    print("\nCut off the nonsense")
    print(f"  only the three best: {', '.join(only_best(SOUP, 3))}")
    print(f"  only what makes up 95%: {', '.join(only_likely(SOUP, 0.95))}")
    sure = {"salt": 9.0, "pepper": 3.0, "sand": 1.0}
    print(f"  if it is quite sure: {', '.join(only_likely(sure, 0.95))}")

    print("\nNot the same again")
    r, words, plain = random.Random(1), [], []
    for _ in range(6):
        words.append(draw(not_again(SOUP, words), r, 0.7))
    r = random.Random(1)
    for _ in range(6):
        plain.append(draw(SOUP, r, 0.7))
    print(f"  without the rule: {', '.join(plain)}")
    print(f"  with the rule:    {', '.join(words)}")

    print("\nThe best sentence")
    for name, (s, c) in (("word by word", step_by_step()), ("two drafts", several_drafts(2))):
        print(f"  {name:<13} {' '.join(s):<21} {c:.0%} likely")


if __name__ == "__main__":
    main()
