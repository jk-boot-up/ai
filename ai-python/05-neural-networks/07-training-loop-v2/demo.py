"""Follows a training that is interrupted by a power cut, and goes on as if nothing had happened."""

import torch
from training import Reader, Trainer, examine, loaders


def main() -> None:
    torch.set_num_threads(2)
    learn, watch, exam = loaders()
    torch.manual_seed(0)
    trainer = Trainer(Reader())
    print("The parts")
    print(f"  {len(learn.dataset):,} digits in {len(learn)} handfuls; a network with {sum(p.numel() for p in trainer.net.parameters()):,} weights")
    x, y = next(iter(learn))
    print(f"  one handful: {list(x.shape)} points, {list(y.shape)} answers")

    print("\nRound after round")
    for _ in range(10):
        trainer.one_round(learn)
        if trainer.round in (1, 2, 5, 10):
            loss, right, _ = examine(trainer.net, watch)
            print(f"  round {trainer.round:>2}: surprise {trainer.history[-1]:.3f} while learning, {loss:.3f} on watched digits, {right:.0%} right")

    print("\nA power cut")
    stored = trainer.store()
    print(f"  stored after round {trainer.round}: {len(stored) / 1000:.0f} kB")
    again = Trainer(Reader())
    print(f"  a new network reads {examine(again.net, watch)[1]:.0%}")
    again.load(stored)
    print(f"  after loading: {examine(again.net, watch)[1]:.0%}, and it goes on with round {again.round + 1}")
    for _ in range(10):
        again.one_round(learn)

    print("\nThe exam")
    loss, right, table = examine(again.net, exam)
    print(f"  {right:.1%} right after {again.round} rounds")
    off = table.clone().fill_diagonal_(0)
    d, s = divmod(int(off.argmax()), 10)
    print(f"  the most common mistake: a {d} read as a {s}, {off.max()} times")

    print("\nThe forgotten line")
    torch.manual_seed(0)
    careless = Trainer(Reader())
    careless.way.zero_grad = lambda: None
    for _ in range(3):
        careless.one_round(learn)
    torch.manual_seed(0)
    careful = Trainer(Reader())
    for _ in range(3):
        careful.one_round(learn)
    print(f"  after three rounds: {examine(careful.net, watch)[1]:.0%} right; if the slopes are never cleared: {examine(careless.net, watch)[1]:.0%}")


if __name__ == "__main__":
    main()
