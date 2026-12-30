# Multilayer Network

**One neuron cannot understand a light with two switches. Three neurons in two layers can.**

![one hard question becomes three easy ones](docs/images/three-neurons-are-enough.svg)

A single neuron draws one straight line. If the outputs of some neurons are the inputs of others, the network can draw any shape at all.

Two things are needed for that: a layer in the middle, and a bend after each layer. Without the bend, a hundred layers are no better than one. This project builds such networks by hand, so that you see that there is no magic inside.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **layer** | neurons side by side that all see the same numbers |
| **hidden layer** | a layer between the inputs and the answer |
| **activation, or bend** | a simple function after each neuron, such as: below zero becomes zero |
| **relu** | the most common bend: max(0, x) |
| **parameter** | a weight or a bias |
| **universal approximation** | with enough hidden neurons, a network can follow any smooth curve |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer, layers of width w | O(w²) for each layer | O(w²) for each layer | O(w²) for each layer |
| Space | O(w²) for each layer | the same | the same |
| Neurons to follow a curve | straight: one | smooth: a few dozen | many inputs: the number can explode |

## The code

From [network.py](network.py):

```python
@dataclass
class Layer:
    """Several neurons side by side. Each column of `weights` belongs to one neuron."""

    weights: np.ndarray
    bias: np.ndarray
    bend: Callable[[np.ndarray], np.ndarray] = relu

    def __call__(self, x: np.ndarray) -> np.ndarray:
        """O(inputs * neurons) for each example, all in one multiplication of matrices."""
        return self.bend(x @ self.weights + self.bias)
```

```python
@dataclass
class Network:
    layers: list[Layer]

    def __call__(self, x: np.ndarray) -> np.ndarray:
        for layer in self.layers:
            x = layer(x)
        return x

    @property
    def size(self) -> int:
        """How many numbers could be learned."""
        return sum(layer.weights.size + layer.bias.size for layer in self.layers)
```

```python
def one_but_not_both() -> Network:
    """Three neurons, set by hand. The first asks: at least one? The other one: both? The last one: the first, but not the other?"""
    hidden = Layer(np.array([[1.0, 1.0], [1.0, 1.0]]), np.array([-0.5, -1.5]), step)
    return Network([hidden, Layer(np.array([[1.0], [-2.0]]), np.array([-0.5]), step)])
```

```python
def imitate(curve: Callable[[np.ndarray], np.ndarray], steps: int) -> Network:
    """A network that follows a curve between 0 and 1 with a staircase of so many steps."""
    places = np.arange(steps) / steps
    values = curve(places + 0.5 / steps)
    return bumps(places - 1e-9, np.diff(values, prepend=0.0))
```

| File | What is in it |
| --- | --- |
| [network.py](network.py) | A network of layers: every layer weighs the numbers of the one before, and bends them. Only forwards, nothing is learned yet. |
| [demo.py](demo.py) | Follows a light with two switches, which one neuron cannot understand, and three neurons can. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_network.py](test_network.py) | Tests of the layers and of the networks built by hand. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving out the bend | Then all layers together are only one straight line |
| Bending the last layer when any number is allowed as an answer | Leave the last one as it is, or it can never say less than zero |
| Mixing up rows and columns | Here, a row is an example, and a column of the weights is a neuron |

## When to use it, and when not

- **Yes:** When straight lines are not enough
- **No:** When a line does the job: it can be explained, and a network cannot

## Try it yourself

1. How many weights and biases does a network with 64 inputs, 128 hidden neurons and 10 answers have?

   <details><summary>Answer</summary>

   64·128 + 128 + 128·10 + 10 = 9,610.

   </details>

2. Which bend is used in the light?

   <details><summary>Answer</summary>

   The step: 1 above zero, otherwise 0.

   </details>

3. Three layers without a bend. Which single layer does the same?

   <details><summary>Answer</summary>

   The one whose weights are the product of the three tables.

   </details>

## Sources

- Cybenko, 1989; Hornik, Stinchcombe and White, *Multilayer Feedforward Networks are Universal Approximators*, 1989.

---

Neural networks. [All projects](../../index.md)
