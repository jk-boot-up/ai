# Activations and Starting Values

**A whisper goes through twenty children. Does it arrive, does it die away, or does it become a scream?**

![small differences in each layer add up](docs/images/too-soft-too-loud.svg)

For many years, deep networks simply did not learn, and hardly anybody knew why. The answer is almost embarrassing: the weights began with the wrong size, and the bend in each neuron swallowed the blame on its way back.

With the right starting values and a better bend, the same network suddenly learns within seconds.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 50 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **activation** | the bend after each neuron |
| **sigmoid** | bends everything into the space between 0 and 1 |
| **tanh** | bends everything into the space between -1 and 1 |
| **relu** | below zero becomes zero, everything else stays |
| **vanishing gradient** | the blame gets smaller and smaller on its way back |
| **exploding gradient** | it gets larger and larger |
| **He and Xavier** | two rules for the size of the starting weights |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Strength after L layers, factor f for each | f = 1: it stays | f near 1: slowly weaker or stronger | f to the power of L: gone, or exploded |
| Time | O(L · w²) | O(L · w²) | O(L · w²) |
| Learning | begins at once | begins slowly | never begins |

## The code

From [signals.py](signals.py):

```python
def good_size(bend: str, inputs: int) -> float:
    """How large the starting weights should be, so that a signal keeps its strength: Xavier for tanh and sigmoid, He for relu."""
    return float(np.sqrt((2 if bend == "relu" else 1) / inputs))
```

```python
def journey(bend: str, size: float, layers: int = 20, width: int = 200, seed: int = 0) -> tuple[list[float], list[float]]:
    """Sends 100 random examples through the layers and a slope back. Returns the strength after each layer, both ways."""
    f, slope = BENDS[bend]
    rng = np.random.default_rng(seed)
    a = rng.normal(0, 1, (100, width))
    weights, seen, forwards = [], [], []
    for _ in range(layers):
        W = rng.normal(0, size, (width, width))
        z = a @ W
        a = f(z)
        weights.append(W)
        seen.append((z, a))
        forwards.append(float(a.std()))
    back = rng.normal(0, 1, a.shape)
    backwards = []
    for W, (z, a) in zip(reversed(weights), reversed(seen), strict=True):
        back = (back * slope(z, a)) @ W.T
        backwards.append(float(back.std()))
    return forwards, backwards[::-1]
```

```python
def learn(bend: str, size: float | None, X: np.ndarray, y: np.ndarray, rounds: int = 300, rate: float = 0.1, seed: int = 0) -> list[float]:
    """A network with six hidden layers of 24 neurons learns yes or no. `size` None means good starting values. Returns the loss after each round."""
    f, slope = BENDS[bend]
    rng = np.random.default_rng(seed)
    sizes = [X.shape[1], *[24] * 6, 1]
    W = [rng.normal(0, good_size(bend, a) if size is None else size, (a, b)) for a, b in zip(sizes, sizes[1:], strict=False)]
    b = [np.zeros(s) for s in sizes[1:]]
    history = []
    for _ in range(rounds):
        inputs, zs = [X], []
        for i in range(len(W)):
            zs.append(inputs[-1] @ W[i] + b[i])
            inputs.append(f(zs[-1]) if i < len(W) - 1 else 1 / (1 + np.exp(-np.clip(zs[-1], -500, 500))))
        p = inputs[-1]
        history.append(float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12))))
        blame = (p - y) / len(X)
        for i in reversed(range(len(W))):
            down, side = inputs[i].T @ blame, blame.sum(axis=0)
            if i:
                blame = (blame @ W[i].T) * slope(zs[i - 1], inputs[i])
            W[i] -= rate * down
            b[i] -= rate * side
    return history
```

| File | What is in it |
| --- | --- |
| [signals.py](signals.py) | What happens to a signal on its way through many layers, forwards and backwards, with different bends and starting values. |
| [demo.py](demo.py) | Follows a whisper through a row of twenty children, and finds out why some networks never begin to learn. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_signals.py](test_signals.py) | Tests of the bends, the journey and the learning. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| All weights zero | Then all neurons do the same for ever. Begin with small random numbers. |
| Any small random numbers | The size must fit the number of inputs: about √(2/inputs) for relu |
| Sigmoid in deep networks | Its steepest slope is 0.25, so at least three quarters of the blame are lost in each layer |

## When to use it, and when not

- **Yes:** relu, or one of its relatives, in the hidden layers
- **Yes:** sigmoid only at the very end, for yes or no
- **No:** Choosing the starting size by feeling

## Try it yourself

1. In each layer, 0.25 of the blame is left at best. How much is left after ten layers?

   <details><summary>Answer</summary>

   0.25¹⁰, less than one in a million.

   </details>

2. A layer has 200 inputs and relu. How large should the weights be?

   <details><summary>Answer</summary>

   √(2/200) = 0.1.

   </details>

3. What can go wrong with relu?

   <details><summary>Answer</summary>

   A neuron that is always below zero gets no blame any more, and never wakes up again.

   </details>

## Sources

- Glorot and Bengio, 2010; He, Zhang, Ren and Sun, *Delving Deep into Rectifiers*, 2015.

## The same, written in another way

- 05-activations-and-starting-values-v2: with the usual library, not written yet

---

Neural networks. [All projects](../../index.md)
