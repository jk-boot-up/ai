"""Follows a film evening: what should Anna watch, whom nobody has asked about space films yet?"""

import numpy as np
from films import Tastes, by_friends, similar

FILMS = ["Star Dust", "Moon Base", "Robot Heart", "Paris Love", "The Wedding", "Tears"]
PEOPLE = ["Anna", "Ben", "Clara", "David", "Eva"]
STARS = np.array([[5, np.nan, 4, 1, np.nan, 2], [5, 5, 4, 1, 1, np.nan], [1, np.nan, 2, 5, 5, 4], [4, 5, np.nan, 2, 1, 1], [np.nan, 1, 1, 4, 5, 5]], dtype=float)


def cinema(people: int = 300, films: int = 60, known: float = 0.25, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Made-up stars from hidden tastes, and the same table with most of them erased."""
    rng = np.random.default_rng(seed)
    taste, kind = rng.normal(0, 0.8, (people, 2)), rng.normal(0, 0.9, (films, 2))
    full = 3.2 + rng.normal(0, 0.3, (people, 1)) + rng.normal(0, 0.4, films) + taste @ kind.T + rng.normal(0, 0.3, (people, films))
    full = full.round().clip(1, 5)
    return full, np.where(rng.random(full.shape) < known, full, np.nan)


def main() -> None:
    print("Five friends, six films")
    print(f"  {'':<6}" + "".join(f"{f:>13}" for f in FILMS))
    for name, row in zip(PEOPLE, STARS, strict=True):
        print(f"  {name:<6}" + "".join(f"{'?' if np.isnan(v) else int(v):>13}" for v in row))

    print("\nWho has the same taste as Anna")
    for i in range(1, 5):
        print(f"  {PEOPLE[i]:<6} {similar(STARS[0], STARS[i]):+.2f}")

    print("\nWhat Anna has not seen")
    for film in np.flatnonzero(np.isnan(STARS[0])):
        plain = np.nanmean(STARS[:, film])
        print(f"  {FILMS[film]:<12} everybody's average {plain:.1f}, for Anna {by_friends(STARS, 0, film):.1f}")

    full, seen = cinema()
    hidden = np.isnan(seen)
    model = Tastes().fit(seen)
    print("\nA whole cinema")
    print(f"  {full.shape[0]} people, {full.shape[1]} films, {1 - hidden.mean():.0%} of the stars are known")
    guesses = {"the average of all": np.full(full.shape, np.nanmean(seen)), "the average of the film": np.broadcast_to(np.nanmean(seen, axis=0), full.shape), "hidden tastes": model.stars()}
    for name, guess in guesses.items():
        print(f"  {name:<24} wrong by {np.abs(guess - full)[hidden].mean():.2f} stars")

    print("\nHow many hidden tastes")
    for size in (0, 1, 2, 5, 10):
        s = Tastes(size).fit(seen).stars()
        print(f"  {size:>2}: known stars {np.abs(s - full)[~hidden].mean():.2f}, hidden ones {np.abs(s - full)[hidden].mean():.2f}")


if __name__ == "__main__":
    main()
