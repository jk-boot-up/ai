# Perceptron

**One neuron says yes or no. It learns only when it is wrong, and there is a puzzle that it can never solve.**

![two, plus one, minus two: above zero, so walk](docs/images/a-neuron-weighs.svg)

Everything that is called artificial intelligence today is made of this one small part, copied billions of times. It takes a few numbers, weighs each of them, adds them up, and says yes if the sum is large enough.

It learns with a rule that a child could follow: if you were right, change nothing. If you were wrong, move your weights a little towards the truth.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **neuron** | weighs its inputs, adds them up, and decides |
| **weight** | how important an input is, and in which direction |
| **bias** | how much the neuron leans towards yes, before it has seen anything |
| **epoch, or round** | going through all examples once |
| **linearly separable** | a straight line can divide yes from no |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n examples, k inputs, r rounds | O(n · k): right from the start | O(n · k · r) | never finished, if no straight line exists |
| Time for one answer | O(k) | O(k) | O(k) |
| Space | O(k) | O(k) | O(k) |

If a straight line can divide the examples, this rule surely finds one after a limited number of mistakes. That was proved in 1962.

## The code

From [neuron.py](neuron.py):

```python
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
```

| File | What is in it |
| --- | --- |
| [neuron.py](neuron.py) | One neuron: it weighs its inputs, adds them up, and says yes or no. After a mistake, it moves its weights a little. |
| [demo.py](demo.py) | Follows somebody who decides whether to go for a walk, and teaches a neuron to decide in the same way. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_neuron.py](test_neuron.py) | Tests of the neuron. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting the bias | Then the line must always go through zero |
| Waiting for a perfect round that never comes | Set a limit for the rounds |
| Thinking of a real brain cell | It is a very rough copy. Planes do not flap their wings either. |

## When to use it, and when not

- **Yes:** To understand the smallest part of every network
- **No:** Real tasks: logistic regression does the same, and also says how sure it is

## Try it yourself

1. The weights are +2, +1 and -2, the bias is 0. It is sunny, and you are tired. What does the neuron say?

   <details><summary>Answer</summary>

   2 - 2 = 0, which is not above zero: home.

   </details>

2. Which weights solve "both are needed"?

   <details><summary>Answer</summary>

   For example +1 and +1, with a bias of -1.5.

   </details>

3. Why can no line solve "one, but not both"?

   <details><summary>Answer</summary>

   The two yes points lie on opposite corners. Every line that has both on one side also has a no there.

   </details>

## Sources

- Rosenblatt, *The Perceptron*, 1958; Novikoff, 1962, for the proof; Minsky and Papert, *Perceptrons*, 1969, for the puzzle.

---

Neural networks. [All projects](../../index.md)
