"""Follows a receipt from the pocket into a network that answers questions."""

import torch
from receipt import ASKS, Reader, learn, receipts, reply, right


def main() -> None:
    torch.set_num_threads(2)
    x, _, texts = receipts(1, 3)
    print("A receipt")
    for row in texts[0]:
        print(f"  {row}")
    print(f"  as a picture: {x[0].numel()} dots, cut into 36 pieces")

    m = Reader()
    learn(m)
    print("\nAsk something")
    there = [t[:3].lower() for t in texts[0][:-1]]
    for q in (f"what does the {there[0]} cost", f"what does the {there[-1]} cost", *ASKS[8:]):
        print(f"  {q}? {reply(m, x[0], q)}")

    print("\nHow often is it right")
    for k, v in right(m).items():
        print(f"  {k:<10} {v:.0%}")

    print("\nWhat is not on it")
    gone = next(a for a in ASKS[:8] if a.split()[3] not in there)
    print(f"  {gone}? {reply(m, x[0], gone)}")
    naive = Reader(seed=1)
    learn(naive, 400, tricks=False)
    print(f"  a model that was never asked such a thing: {reply(naive, x[0], gone)}, and it is wrong in {1 - right(naive)['not on it']:.0%} of such cases")

    print("\nA crumpled receipt")
    for noise in (0.25, 0.5, 0.8):
        r = right(m, noise)
        print(f"  noise {noise:<4}: price {r['price']:.0%}, total {r['total']:.0%}")


if __name__ == "__main__":
    main()
