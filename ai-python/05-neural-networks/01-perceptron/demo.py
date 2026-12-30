"""Follows somebody who decides whether to go for a walk, and teaches a neuron to decide in the same way."""

from neuron import Neuron

QUESTIONS = ["sunny", "a friend comes along", "tired"]
WALKS = [((1, 1, 0), 1), ((1, 0, 0), 1), ((0, 1, 0), 1), ((0, 0, 0), 0), ((1, 1, 1), 1), ((1, 0, 1), 0), ((0, 1, 1), 0), ((0, 0, 1), 0)]
CORNERS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def words(x: tuple[int, ...]) -> str:
    return ", ".join(q for q, v in zip(QUESTIONS, x, strict=True) if v) or "nothing of it"


def show(neuron: Neuron) -> str:
    return f"weights {', '.join(f'{w:+.0f}' for w in neuron.weights)}, bias {neuron.bias:+.0f}"


def main() -> None:
    print("Eight days")
    for x, went in WALKS:
        print(f"  {words(x):<34} {'walk' if went else 'home'}")

    print("\nA neuron that knows nothing")
    neuron = Neuron(3)
    print(f"  {show(neuron)}: right on {sum(neuron(x) == t for x, t in WALKS)} of 8 days")

    print("\nThe first mistake")
    neuron.correct(*WALKS[0])
    print(f"  sunny, and a friend comes along: it said home, but the truth is walk; now {show(neuron)}")

    print("\nRound by round")
    neuron = Neuron(3)
    for i, mistakes in enumerate(neuron.learn(WALKS)):
        print(f"  round {i + 1}: {mistakes} mistake{'' if mistakes == 1 else 's'}")
    print(f"  {show(neuron)}")

    print("\nA decision")
    x = (1, 1, 1)
    print(f"  {words(x)}: {' '.join(f'{w:+.0f}' for w in neuron.weights)} and the bias {neuron.bias:+.0f} make {neuron.total(x):+.0f}: {'walk' if neuron(x) else 'home'}")

    print("\nThe puzzle")
    for name, rule in (("one of both is enough", lambda a, b: a or b), ("both are needed", lambda a, b: a and b), ("one, but not both", lambda a, b: a != b)):
        n = Neuron(2)
        history = n.learn([(c, int(rule(*c))) for c in CORNERS])
        print(f"  {name:<22} " + (f"learned after {len(history)} rounds" if not history[-1] else f"never learned: still {history[-1]} mistakes after {len(history)} rounds"))


if __name__ == "__main__":
    main()
