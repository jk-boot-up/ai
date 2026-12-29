# Logistic Regression

**Will this customer leave? A sum of what is known is bent into a chance between zero and one.**

![any number goes in, a chance comes out](docs/images/bend-the-line.svg)

Many questions want a yes or a no. Will the customer leave? Is this mail spam? Logistic regression answers with a chance, and leaves the decision to you.

It is linear regression with one small bend at the end. This bend, and the loss that goes with it, are exactly what sits at the end of nearly every neural network that chooses between two answers.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **sigmoid** | the curve that turns any number into one between 0 and 1 |
| **classification** | the answer is a kind, such as leaves or stays, and not an amount |
| **log loss, or cross-entropy** | the average surprise at what really happened |
| **threshold, or limit** | from which chance on you act |
| **odds** | chance for, divided by chance against |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n customers, k facts, s steps | O(s · n · k) | O(s · n · k) | O(s · n · k) |
| Time for one answer | O(k) | O(k) | O(k) |
| Space | O(k) | O(k) | O(n · k) |
| Quality | one straight border divides the kinds | a good first model | the kinds are wrapped around each other |

The slope of this loss is very simple: the mistake, chance minus truth, times what is known. The same formula as in linear regression.

## The code

From [leaving.py](leaving.py):

```python
def squash(z: float) -> float:
    """The sigmoid: turns any number into one between 0 and 1. Far below zero gives nearly 0, zero gives one half."""
    return 1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z))
```

```python
@dataclass
class Leaving:
    """weights and start are learned by walking downhill on the average surprise (the cross-entropy)."""

    weights: list[float] = field(default_factory=list)
    start: float = 0.0
    losses: list[float] = field(default_factory=list)

    def chance(self, customer: Customer) -> float:
        return squash(sum(w * x for w, x in zip(self.weights, customer, strict=True)) + self.start)

    def loss(self, customers: list[Customer], left: list[bool]) -> float:
        """How surprised the model is, on average, by what really happened."""
        total = 0.0
        for customer, truth in zip(customers, left, strict=True):
            p = min(max(self.chance(customer), 1e-12), 1 - 1e-12)
            total -= math.log(p if truth else 1 - p)
        return total / len(customers)

    def learn(self, customers: list[Customer], left: list[bool], rate: float = 0.5, steps: int = 500) -> Leaving:
        """Gradient descent. For each customer, the slope is simply (chance - truth) times what is known. O(steps * customers * facts)."""
        n, k = len(customers), len(customers[0])
        self.weights, self.start, self.losses = [0.0] * k, 0.0, []
        for _ in range(steps):
            self.losses.append(self.loss(customers, left))
            wrong = [self.chance(c) - t for c, t in zip(customers, left, strict=True)]
            self.weights = [w - rate * sum(e * c[j] for e, c in zip(wrong, customers, strict=True)) / n for j, w in enumerate(self.weights)]
            self.start -= rate * sum(wrong) / n
        return self

    def right(self, customers: list[Customer], left: list[bool], limit: float = 0.5) -> float:
        return sum((self.chance(c) >= limit) == t for c, t in zip(customers, left, strict=True)) / len(customers)
```

| File | What is in it |
| --- | --- |
| [leaving.py](leaving.py) | Will this customer leave? A line that is bent into a chance between 0 and 1. |
| [demo.py](demo.py) | Follows a telephone company that wants to know which customers will leave. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_leaving.py](test_leaving.py) | Tests of the curve, the slope and the learning. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using a plain line for yes and no | It says things like 130% or -20% |
| Always deciding at 50% | If a call costs little and a lost customer costs a lot, call from 20% on |
| Reading 0.7 as "yes" | Three of ten such customers stay. It is a chance, not a verdict. |
| Computing e to the power of 1000 | The number is too large for the computer. The code treats both sides of zero separately. |

## When to use it, and when not

- **Yes:** Yes or no, with a chance that people can understand
- **Yes:** As the simplest model that others have to beat
- **No:** When facts only matter in combination: use trees, or a neural network

## Try it yourself

1. A customer has 2 complaints and 4 years. What is the sum, and roughly the chance?

   <details><summary>Answer</summary>

   1.20 · 2 - 0.51 · 4 - 0.16 = 0.2, so about 55%.

   </details>

2. How many years make up for one complaint?

   <details><summary>Answer</summary>

   1.20 / 0.51, so a little more than two years.

   </details>

3. Why does learning begin with a surprise of 0.693?

   <details><summary>Answer</summary>

   All chances are one half then, and the natural logarithm of 2 is 0.693: the surprise of a coin.

   </details>

## Sources

- Cox, *The Regression Analysis of Binary Sequences*, 1958.
- The customers are made up.

## The same, written in another way

- [04-logistic-regression-v2](../04-logistic-regression-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
