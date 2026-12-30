# Backpropagation

**The cake is too dark. Who is to blame, and by how much? Walk back through the kitchen, and ask everybody once.**

![one more flour makes it six darker](docs/images/walk-back-through-the-kitchen.svg)

This is the most important idea of the whole course. A network has made a mistake. Which of its million weights should change, in which direction, and how much?

You could try each weight one by one, and it would take for ever. Backpropagation finds all the answers in a single walk backwards. Every network that you have ever heard of was trained like this.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **forward pass** | the numbers go from the input to the answer |
| **loss** | how wrong the answer is, as one number |
| **backward pass** | the blame goes from the answer back to every weight |
| **chain rule** | along a chain, slopes are multiplied |
| **gradient** | all slopes together |
| **training** | forwards, backwards, a small step, and again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for all slopes, w weights | O(w): one walk back | O(w) | O(w) |
| Time by trying each weight | O(w²) | O(w²) | O(w²) |
| Space | O(w + hidden numbers) | the same | every hidden number must be kept until the way back |
| Learning, r rounds | O(r · w · n) | O(r · w · n) | it can get stuck, or never begin |

## The code

From [network.py](network.py):

```python
def forward(params: list[np.ndarray], X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """One hidden layer with tanh, and one answer between 0 and 1. Returns the hidden numbers and the answers."""
    W1, b1, W2, b2 = params
    H = np.tanh(X @ W1 + b1)
    return H, 1 / (1 + np.exp(-(H @ W2 + b2)))
```

```python
def loss(params: list[np.ndarray], X: np.ndarray, y: np.ndarray) -> float:
    """How surprised the network is by the truth (cross-entropy)."""
    p = forward(params, X)[1]
    return float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12)))
```

```python
def backward(params: list[np.ndarray], X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
    """The slope for every weight, in one walk back. It costs about as much as two walks forwards."""
    W1, b1, W2, b2 = params
    H, p = forward(params, X)
    blame_out = (p - y) / len(X)                        # how much each answer was too high
    blame_hidden = (blame_out @ W2.T) * (1 - H**2)      # each hidden neuron gets blame along its weights
    return [X.T @ blame_hidden, blame_hidden.sum(axis=0), H.T @ blame_out, blame_out.sum(axis=0)]
```

```python
def by_trying(params: list[np.ndarray], X: np.ndarray, y: np.ndarray, tiny: float = 1e-5) -> list[np.ndarray]:
    """The same slopes, but by moving each weight a tiny bit and looking. Two walks forwards for every single weight."""
    slopes = [np.zeros_like(p) for p in params]
    for p, s in zip(params, slopes, strict=True):
        for i in np.ndindex(p.shape):
            old = p[i]
            p[i] = old + tiny
            up = loss(params, X, y)
            p[i] = old - tiny
            s[i] = (up - loss(params, X, y)) / (2 * tiny)
            p[i] = old
    return slopes
```

```python
def learn(params: list[np.ndarray], X: np.ndarray, y: np.ndarray, rounds: int, rate: float = 0.5) -> list[float]:
    """Walks downhill with all weights at once. Changes `params` and returns the loss after each round."""
    history = []
    for _ in range(rounds):
        for p, s in zip(params, backward(params, X, y), strict=True):
            p -= rate * s
        history.append(loss(params, X, y))
    return history
```

| File | What is in it |
| --- | --- |
| [network.py](network.py) | Backpropagation: send the numbers forwards, then send the blame backwards, layer by layer. |
| [demo.py](demo.py) | Follows a burnt cake back through the kitchen, and lets a network learn from its mistakes in the same way. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_network.py](test_network.py) | Tests of the slopes and of the learning. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A sign or a table turned the wrong way round | Compare with trying it out, on a tiny network. The two must agree. |
| Changing the weights while the blame is still on its way | First all slopes, then all steps |
| All weights equal at the beginning | Then all hidden neurons get the same blame, and stay the same for ever |

## When to use it, and when not

- **Yes:** Always, if something is learned and everything in it is smooth
- **No:** Writing it by hand for large networks: the next project does it automatically

## Try it yourself

1. Dough 4 times heat 3 is 12. How much darker does one more dough make the cake?

   <details><summary>Answer</summary>

   3, as much as the heat.

   </details>

2. A weight has a slope of -0.2. Should it grow or shrink?

   <details><summary>Answer</summary>

   Grow, because then the mistake becomes smaller.

   </details>

3. Why must the hidden numbers be kept?

   <details><summary>Answer</summary>

   On the way back, the slope of each bend depends on them.

   </details>

## Sources

- Rumelhart, Hinton and Williams, *Learning Representations by Back-propagating Errors*, 1986; Linnainmaa, 1970.

---

Neural networks. [All projects](../../index.md)
