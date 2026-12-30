"""Follows a boat on a river that learns to find the landing stage, and to stay curious for long enough."""

import torch
from habit import Boat, learn_boat, learn_pole, network, still_to_come


def main() -> None:
    torch.set_num_threads(1)
    print("A boat on the river")
    net = network(11, 3)
    _, _, pay = Boat(500, 1).play(net)
    print(f"  a boat that knows nothing is at the landing stage for {pay.sum(0).mean():.1f} of 20 moments")

    print("\nThe pay comes late")
    print("  paid       0 0 0 1 1")
    print("  to come    " + " ".join(f"{v:.2f}" for v in still_to_come(torch.tensor([0.0, 0, 0, 1, 1]), 0.9).tolist()))

    print("\nIt learns")
    net, earned, doubt = learn_boat()
    for i in (1, 10, 30, 60):
        print(f"  round {i:>2}: {earned[i - 1]:>4.1f} moments at the stage, undecided {doubt[i - 1]:.2f}")

    print("\nIts habit")
    with torch.no_grad():
        p = net(torch.eye(11)).softmax(1)
    print("  place      " + " ".join(f"{i:>4}" for i in range(11)))
    for k, name in enumerate(("left", "stay", "right")):
        print(f"  {name:<10} " + " ".join(f"{v:>4.0%}" for v in p[:, k]))

    print("\nStay curious")
    for curious in (0.0, 0.01, 1.0):
        ends = [sum(learn_boat(curious, seed=s)[1][-5:]) / 5 for s in range(3)]
        print(f"  bonus {curious:<4}: {sum(ends) / 3:.1f} moments at the end")

    print("\nThe pole, once more")
    h = learn_pole()
    print("  " + ", ".join(f"round {i}: {h[i - 1]:.0f}" for i in (1, 10, 20, 30)))


if __name__ == "__main__":
    main()
