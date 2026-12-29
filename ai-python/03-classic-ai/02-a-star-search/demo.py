"""Follows a navigation system that looks for the shortest drive from Ash to Elm."""

from drive import both_ways, shortest, straight

# where each town lies, in kilometres to the east and to the north
PLACES = {"Ash": (30, 20), "Birch": (45, 30), "Cedar": (62, 24), "Elm": (80, 30), "Fir": (45, 8), "Gorse": (68, 8), "Hazel": (18, 32), "Ivy": (6, 38), "Juniper": (14, 10), "Kelp": (2, 4)}
ROADS = both_ways([("Ash", "Birch", 19), ("Birch", "Cedar", 20), ("Cedar", "Elm", 20), ("Ash", "Fir", 20), ("Fir", "Gorse", 24), ("Gorse", "Elm", 27),
                   ("Ash", "Hazel", 17), ("Hazel", "Ivy", 14), ("Ash", "Juniper", 19), ("Juniper", "Kelp", 14)])


def main() -> None:
    print("From Ash to Elm")
    print(f"  the map has {len(PLACES)} towns; from Ash there are roads to {', '.join(ROADS['Ash'])}")

    plain = shortest(ROADS, "Ash", "Elm")
    print("\nThe nearest town first")
    print(f"  the way: {' - '.join(plain.towns)}, {plain.length:g} km")
    print(f"  looked at {len(plain.looked_at)} towns: {', '.join(plain.looked_at)}")

    crow = straight(PLACES, "Elm")
    print("\nA guess of the rest")
    for town, driven in ROADS["Ash"].items():
        print(f"  {town:<8} driven {driven:g}, as the crow flies {crow(town):.0f}, together {driven + crow(town):.0f}")

    clever = shortest(ROADS, "Ash", "Elm", crow)
    print("\nTowards the goal")
    print(f"  the way: {' - '.join(clever.towns)}, {clever.length:g} km")
    print(f"  looked at {len(clever.looked_at)} towns: {', '.join(clever.looked_at)}")

    print("\nA guess that is too high")
    wrong = shortest(ROADS, "Ash", "Elm", lambda town: {"Birch": 90, "Cedar": 60}.get(town, crow(town)))
    print(f"  somebody claims that there are road works near Birch: {' - '.join(wrong.towns)}, {wrong.length:g} km")

    print("\nA large map")
    n = 60
    places = {f"{x},{y}": (x, y) for x in range(n) for y in range(n)}
    grid = both_ways([(f"{x},{y}", f"{x + dx},{y + dy}", 1) for x in range(n) for y in range(n) for dx, dy in ((1, 0), (0, 1)) if x + dx < n and y + dy < n])
    a, b = f"{n // 2},{n // 2}", f"{n - 5},{n // 2}"
    slow, fast = shortest(grid, a, b), shortest(grid, a, b, straight(places, b))
    print(f"  {n * n:,} crossings, {slow.length:g} blocks to go: looked at {len(slow.looked_at):,} without a guess, {len(fast.looked_at)} with a guess")


if __name__ == "__main__":
    main()
