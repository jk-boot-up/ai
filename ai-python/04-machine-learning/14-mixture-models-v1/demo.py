"""Follows a shoe seller who has a pile of foot lengths, and nobody has written down which belong to children."""

import numpy as np
from mixture import begin, history


def feet(seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """400 foot lengths in centimetres. The second list says who is an adult; the program never sees it."""
    rng = np.random.default_rng(seed)
    adult = rng.random(400) < 0.7
    return np.where(adult, rng.normal(26, 1.5, 400), rng.normal(20, 1.8, 400)).round(1), adult


def main() -> None:
    x, adult = feet()
    print("Foot lengths")
    print(f"  {len(x)} feet between {x.min()} and {x.max()} cm, on average {x.mean():.1f} cm")
    print(f"  the first: {', '.join(str(v) for v in x[:6])}")

    steps = history(x, begin(x, 2))
    print("\nBack and forth")
    for i in (0, 1, 5, 20, len(steps) - 1):
        m = steps[i]
        print(f"  round {i:>2}: " + " and ".join(f"{s:.0%} around {c:.1f} cm, width {w:.1f}" for s, c, w in zip(m.share, m.middle, m.width, strict=True)))

    m = steps[-1]
    print("\nWho belongs where")
    for foot in (19.0, 22.0, 23.0, 24.0, 27.0):
        print(f"  {foot:.0f} cm: {m.belongs([foot])[0, 0]:.0%} child, {m.belongs([foot])[0, 1]:.0%} adult")

    print("\nWas it right?")
    said = m.belongs(x)[:, 1] > 0.5
    print(f"  {np.mean(said == adult):.0%} of the feet are put into the right group; {adult.mean():.0%} are really adults")

    print("\nNew feet from the model")
    rng = np.random.default_rng(1)
    bell = rng.choice(2, 5, p=m.share)
    print(f"  made up: {', '.join(f'{v:.1f}' for v in rng.normal(m.middle[bell], m.width[bell]))}")


if __name__ == "__main__":
    main()
