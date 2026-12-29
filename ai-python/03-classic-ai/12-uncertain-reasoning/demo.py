"""Follows somebody who finds wet grass in the morning, and wonders whether it rained at night."""

import random

from garden import GARDEN


def main() -> None:
    print("What causes what")
    for node in GARDEN.nodes:
        print(f"  {node.name:<11}" + (f"depends on {' and '.join(node.causes)}" if node.causes else f"happens in {node.chance[()]:.0%} of all nights"))
    print(f"  {sum(len(n.chance) for n in GARDEN.nodes)} numbers describe everything, in place of {2 ** len(GARDEN.nodes) - 1}")

    print("\nThe grass is wet")
    print(f"  rain before looking outside:    {GARDEN.ask('rain'):.0%}")
    print(f"  rain, now that the grass is wet: {GARDEN.ask('rain', {'wet grass': True}):.0%}")
    print(f"  sprinkler, with wet grass:       {GARDEN.ask('sprinkler', {'wet grass': True}):.0%}")

    print("\nA look at the street")
    print(f"  the street is wet too: rain {GARDEN.ask('rain', {'wet grass': True, 'wet street': True}):.0%}, sprinkler {GARDEN.ask('sprinkler', {'wet grass': True, 'wet street': True}):.0%}")
    print(f"  the street is dry:     rain {GARDEN.ask('rain', {'wet grass': True, 'wet street': False}):.0%}, sprinkler {GARDEN.ask('sprinkler', {'wet grass': True, 'wet street': False}):.0%}")

    print("\nOne cause explains the other away")
    print(f"  wet grass, and we know that the sprinkler was on: rain {GARDEN.ask('rain', {'wet grass': True, 'sprinkler': True}):.1%}")

    print("\nFrom the cause to the effect")
    print(f"  it rained: the grass is wet with {GARDEN.ask('wet grass', {'rain': True}):.0%}, the street with {GARDEN.ask('wet street', {'rain': True}):.0%}")

    print("\nTrying it out")
    answer, kept = GARDEN.play("rain", {"wet grass": True}, 50_000, random.Random(3))
    print(f"  50,000 made-up nights, {kept:,} of them with wet grass: rain in {answer:.0%}")


if __name__ == "__main__":
    main()
