"""One neuron: it weighs its inputs, adds them up, and says yes or no. After a mistake, it moves its weights a little."""

from dataclasses import dataclass, field


@dataclass
class Neuron:
    """Says yes if the weighted sum of the inputs, plus the bias, is above zero."""

    inputs: int
    weights: list[float] = field(default_factory=list)
    bias: float = 0.0

    def __post_init__(self) -> None:
        self.weights = self.weights or [0.0] * self.inputs

    def total(self, x: tuple[float, ...]) -> float:
        """The weighted sum. O(inputs)."""
        return sum(w * v for w, v in zip(self.weights, x, strict=True)) + self.bias

    def __call__(self, x: tuple[float, ...]) -> int:
        return int(self.total(x) > 0)

    def correct(self, x: tuple[float, ...], truth: int) -> bool:
        """After a wrong answer, moves every weight a little towards the truth. Returns whether something had to change."""
        mistake = truth - self(x)
        if mistake:
            self.weights = [w + mistake * v for w, v in zip(self.weights, x, strict=True)]
            self.bias += mistake
        return bool(mistake)

    def learn(self, examples: list[tuple[tuple[float, ...], int]], rounds: int = 100) -> list[int]:
        """Goes through all examples again and again until a round has no mistake. Returns the mistakes of each round."""
        history = []
        for _ in range(rounds):
            history.append(sum(self.correct(x, truth) for x, truth in examples))
            if not history[-1]:
                break
        return history
