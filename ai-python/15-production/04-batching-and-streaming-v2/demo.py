"""Follows an evening in a kitchen that cooks for all of its guests at the same time."""

import asyncio

from kitchen import ANSWERS, Full, Kitchen, evening, learn


async def follow() -> None:
    cook = learn()
    orders = [(2 * i, d) for i, d in enumerate(["cake", "tea", "soup", "egg", "rice", "bread", "tea", "cake", "egg", "soup", "tea", "rice"])]
    _, alone = await evening(cook, 1, orders)
    print("A small cook")
    print(f"  {sum(p.numel() for p in cook.parameters()):,} weights, {len(ANSWERS)} recipes, one letter in each step")
    print(f"  tea: {alone[1].text}")

    print("\nTwelve guests")
    for seats in (1, 4, 8):
        k, g = await evening(cook, seats, orders)
        wait = sum(x.first - x.came for x in g) / len(g)
        print(f"  {seats} at the table: {k.steps:>3} steps, the first letter comes after {wait:.1f} steps")
    print(f"  everybody gets the same answer as alone: {'yes' if [x.text for x in g] == [x.text for x in alone] else 'no'}")

    k = Kitchen(cook)
    work, seen = asyncio.create_task(k.run()), []
    print("\nLetter by letter")
    async for c in k.answer("tea"):
        seen.append(c)
        if len(seen) in (1, 6, 19):
            print(f"  after {k.steps:>2} steps: {''.join(seen)}")
    work.cancel()

    print("\nSomebody leaves")
    for leaves in (False, True):
        k = Kitchen(cook, seats=1)
        cake, tea = k.order("cake"), k.order("tea")
        while tea.done < 0:
            cake.gone = leaves and k.steps >= 10
            k.step()
        print(f"  the cake guest {'leaves after 10 steps' if leaves else 'stays'}: the tea is ready after {tea.done} steps")

    print("\nA full waiting room")
    k, sent = Kitchen(cook, seats=4, room=10), 0
    for _ in range(30):
        try:
            k.order("egg")
        except Full:
            sent += 1
    print(f"  30 come at once, there is room for 10: {sent} are told straight away that it is full")


def main() -> None:
    asyncio.run(follow())


if __name__ == "__main__":
    main()
