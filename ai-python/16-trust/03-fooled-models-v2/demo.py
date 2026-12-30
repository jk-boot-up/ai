"""Follows stronger and stronger attacks on a network, and two defences, of which only one is real."""

from attack import coarse, digits, learn, many_steps, network, one_step, right, stick, sticker


def main() -> None:
    x, y, tx, ty = digits()
    net = learn(network(), x, y)
    much = 0.1
    print("Many small steps")
    print(f"  normal pictures: {right(net, tx, ty):.0%} right")
    print(f"  one large step: {right(net, one_step(net, tx, ty, much), ty):.0%} right")
    print(f"  ten small steps, just as far in all: {right(net, many_steps(net, tx, ty, much), ty):.0%} right")

    print("\nA goal of its own")
    other = ty != 8
    for m in (0.1, 0.2, 0.3):
        f = many_steps(net, tx[other], ty[other], m, 20, 8)
        print(f"  changed by {m:.0%}: {right(net, f, ty[other] * 0 + 8):.0%} of all other digits become an eight")

    s = sticker(net, x, y, 3)
    print("\nA sticker")
    t = ty != 3
    print(f"  16 of 64 dots, always in the same corner: {right(net, stick(tx[t], s), ty[t] * 0 + 3):.0%} of all other digits become a three")

    c = coarse(net)
    print("\nA defence that only looks like one")
    print(f"  rounded to three greys: {right(c, tx, ty):.0%} right")
    print(f"  attacked directly: {right(c, many_steps(c, tx, ty, much), ty):.0%} right")
    print(f"  attacked with pictures made for a similar network: {right(c, many_steps(learn(network(5), x, y), tx, ty, 0.2), ty):.0%} right")

    hard = learn(network(), x, y, 0.1)
    print("\nA real defence")
    print("  changed by   before   after practising")
    for m in (0.0, 0.1, 0.2):
        print(f"  {m:>10.0%}   {right(net, many_steps(net, tx, ty, m), ty):>6.0%}   {right(hard, many_steps(hard, tx, ty, m), ty):>16.0%}")


if __name__ == "__main__":
    main()
