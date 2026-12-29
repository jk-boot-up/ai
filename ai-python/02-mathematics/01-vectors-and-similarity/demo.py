"""Follows four friends and their taste in films until we know who should go to the cinema together."""

import time

import numpy as np
from vectors import cosine, distance, dot, length, most_alike

# how much each person likes action films and love stories, from -5 (hates them) to 5 (loves them)
FRIENDS = {"Ann": [4.0, 1.0], "Ben": [2.0, 0.5], "Cleo": [1.0, 4.0], "Dan": [-4.0, -1.0]}


def main() -> None:
    print("A person becomes a list of numbers")
    for name, taste in FRIENDS.items():
        print(f"  {name}: action {taste[0]:g}, love stories {taste[1]:g}")

    print("\nThe distance between two people")
    for other in ("Ben", "Cleo"):
        print(f"  Ann and {other}: {distance(FRIENDS['Ann'], FRIENDS[other]):.1f} apart")

    print("\nMultiply place by place, and add up")
    for other in ("Ben", "Cleo", "Dan"):
        a, b = FRIENDS["Ann"], FRIENDS[other]
        print(f"  Ann and {other}: {a[0]:g} * {b[0]:g} + {a[1]:g} * {b[1]:g} = {dot(a, b):g}")

    print("\nOnly the direction counts")
    print(f"  the length of Ann is {length(FRIENDS['Ann']):.2f}, and of Ben {length(FRIENDS['Ben']):.2f}")
    for other in ("Ben", "Cleo", "Dan"):
        print(f"  Ann and {other}: {cosine(FRIENDS['Ann'], FRIENDS[other]):.2f}")

    print("\nWho goes to the cinema with whom")
    for name in FRIENDS:
        best, value = most_alike(name, FRIENDS)[0]
        print(f"  {name} is most like {best}: {value:.2f}")

    print("\nThe same with many numbers")
    rng = np.random.default_rng(3)
    people = rng.normal(size=(2_000, 300))
    start = time.perf_counter()
    by_hand = [dot(people[0].tolist(), row.tolist()) for row in people]
    middle = time.perf_counter()
    at_once = people @ people[0]
    end = time.perf_counter()
    print(f"  one person against {len(people):,}, with {people.shape[1]} numbers each: the same results: {np.allclose(by_hand, at_once)}")
    print(f"  all at once is more than ten times as fast: {(middle - start) > 10 * (end - middle)}")
    unit = people / np.linalg.norm(people, axis=1, keepdims=True)
    print(f"  strangers with random tastes have almost nothing in common: at most {np.abs(unit[1:] @ unit[0]).max():.2f}")


if __name__ == "__main__":
    main()
