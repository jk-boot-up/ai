"""Follows a network that watches a ball, and then closes its eyes."""

import torch
from world import World, film, learn, off, plan_ahead, really, straight_on


def main() -> None:
    torch.set_num_threads(2)
    x, push, where = film(1, 8, seed=4)
    print("A small world")
    print(f"  a film: {x.shape[1]} pictures with {x.shape[2]} dots each")
    print("  the ball is at " + ", ".join(f"{a:.1f}/{b:.1f}" for a, b in where[0].tolist()))
    print("  pushes: " + ", ".join({-1: "left", 0: "none", 1: "right"}[int(p)] for p in push[0]))

    net = World()
    before = off(net, 1)[0]
    learn(net)
    print("\nWatch and guess")
    print(f"  the next picture: {before:.1f} dots off before, {off(net, 1)[0]:.2f} after many films")

    print("\nDream on")
    mine, plain = off(net, 12), straight_on(12)
    for t in (1, 3, 6, 12):
        print(f"  {t:>2} steps ahead: the dream is {mine[t - 1]:.1f} dots off, always straight on {plain[t - 1]:.1f}")

    print("\nDreaming has to be practised")
    awake = World(seed=1)
    learn(awake, dream=False)
    a = off(awake, 12)
    print(f"  the next picture {a[0]:.2f} dots off, but 6 steps ahead {a[5]:.1f}, and 12 steps ahead {a[11]:.1f}")

    print("\nTry it out in the dream")
    x, push, where = film(40, 6, seed=9)
    got = {"does nothing": [], "tries 200 dreams": []}
    for i in range(40):
        speed = where[i, 4] - where[i, 3]
        speed[0] = (speed[0]).clamp(-1, 1)
        goal = 9.0 if where[i, 4, 0] < 6 else 2.0
        best = plan_ahead(net, x[i : i + 1, :5], torch.cat([push[i : i + 1, :4], torch.zeros(1, 1)], 1), goal)
        for name, p in (("does nothing", torch.zeros(6)), ("tries 200 dreams", best)):
            end = really(where[i, 4], speed, torch.cat([torch.zeros(1), p]))
            got[name].append(abs(end[0].item() - goal))
    for name, d in got.items():
        print(f"  {name:<17} the ball ends {sum(d) / 40:.1f} dots away from the goal")


if __name__ == "__main__":
    main()
