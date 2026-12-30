"""Follows a player who balances a pole, and a coach who comments on every single push."""

import torch
from coach import Team, better_than_expected, exam, learn


def main() -> None:
    torch.set_num_threads(1)
    team = Team()
    print("A player and a coach")
    p, c = (sum(q.numel() for q in part.parameters()) for part in (team.player, team.coach))
    print(f"  the player has {p} weights, the coach {c}; before training the pole stands for {exam(team):.0f} steps")

    print("\nBetter or worse than expected")
    said, hope = torch.tensor([[10.0], [10.0], [10.0]]), torch.tensor([[10.0], [10.0], [3.0]])
    zero = torch.zeros(3, 1)
    for name, trust in (("only this step", 0.0), ("with what follows", 0.95)):
        g = better_than_expected(said, said[-1], zero, zero, hope, 1.0, trust)
        print(f"  {name:<18} " + ", ".join(f"{v:+.2f}" for v in g[:, 0].tolist()))

    print("\nThey train together")
    marks = learn(team)
    for i in (1, 2, 4, 8, 30):
        print(f"  round {i:>2}: {marks[i - 1]:.0f} steps")

    print("\nWhat the coach says")
    with torch.no_grad():
        for name, s in (("upright in the middle", [0, 0, 0, 0]), ("at the edge of the track", [2.3, 1.0, 0, 0]), ("almost fallen", [0, 0, 0.2, 2.0])):
            choice, v = team(torch.tensor([s], dtype=torch.float32))
            print(f"  {name:<25} {v.item():>5.1f} points to come; player pushes right with {choice.probs[0, 1]:.0%}")

    print("\nNot too far in one go")
    for name, limit in (("careful", 0.2), ("without a limit", 1e9)):
        runs = [learn(Team(s), 12, again=8, rate=0.01, limit=limit, seed=s) for s in range(3)]
        print(f"  {name:<16} last five rounds {sum(sum(r[-5:]) for r in runs) / 15:.0f} steps on average, the worst {min(min(r[-5:]) for r in runs):.0f}")


if __name__ == "__main__":
    main()
