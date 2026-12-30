"""Follows a car that must know for every point of its camera whether it is road."""

import torch
from road import OnlyLight, Painter, border, drive, fit, learn, paint, points_right


def main() -> None:
    torch.set_num_threads(1)
    X, Y = drive(400, 0)
    X_new, Y_new = drive(200, 1)
    print("Through the windscreen")
    print(f"  {len(X)} photos of {X.shape[2]} x {X.shape[3]} points; {Y.mean():.0%} of all points are road")
    nothing = torch.zeros_like(Y_new, dtype=torch.bool)
    print(f"  saying never road: {points_right(nothing, Y_new):.0%} of the points right, but the fit is {fit(nothing, Y_new):.2f}")

    print("\nThree painters")
    edge, best = border(Y_new), None
    for name, net in (("only the brightness", OnlyLight()), ("without bridges", Painter(False)), ("with bridges", Painter(True))):
        learn(net, X, Y)
        said, best = paint(net, X_new), net
        print(f"  {name:<20} points {points_right(said, Y_new):.1%}, fit {fit(said, Y_new):.2f}, at the edge of the road {points_right(said[edge], Y_new[edge]):.0%}")

    print("\nA new photo")
    said = paint(best, X_new[:1])[0, 0]
    for r in range(0, 32, 2):
        truth = "".join("##" if v else ". " for v in Y_new[0, 0, r])
        print(f"  {truth}   {''.join('##' if v else '. ' for v in said[r])}".rstrip())

    print("\nThe way through")
    x = X_new[:1]
    sizes = [x.shape[-1]]
    for d in best.down:
        x = torch.nn.functional.max_pool2d(d(x), 2)
        sizes.append(x.shape[-1])
    print(f"  down {' -> '.join(map(str, sizes))}, and up again {' -> '.join(map(str, sizes[::-1]))}; {sum(p.numel() for p in best.parameters()):,} weights")


if __name__ == "__main__":
    main()
