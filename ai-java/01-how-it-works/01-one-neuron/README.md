# One Neuron in Java

**A café wants to know which guests will come back. The smallest part of every AI finds it out in a few lines of Java.**

![all weights are zero: fifty percent for everybody](docs/images/a-neuron-that-knows-nothing.svg)

Every AI of today is made of one small part, copied billions of times. It weighs a few numbers, adds them up, and says how likely a yes is.

Here is this part as a plain Java class, without any library. It learns from twelve guests of a café, by taking one small step against each mistake.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Perceptron](../../../ai-python/05-neural-networks/01-perceptron/README.md), also as [an animation](../../../ai-python/05-neural-networks/01-perceptron/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 50 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **neuron** | weighs its inputs, adds them up, and turns the sum into a chance |
| **weight** | how much an input counts, and in which direction |
| **bias** | what the neuron says when all inputs are zero |
| **training** | changing the weights a little after each mistake, many times |
| **surprise, or loss** | how wrong the chances were, as one number that should become small |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n guests, k inputs, r rounds | O(n · k), if one round is enough | O(n · k · r) | never perfect, if two equal guests did different things |
| Time for one answer | O(k) | O(k) | O(k) |
| Space | O(k) | O(k) | O(k) |
| Quality on these twelve | 12 right | 11 right, after ten rounds | 6 right, before learning: a coin |

The simple rival is a coin, or a rule that somebody guesses. The neuron has to beat both, and on new guests, not only on those that it has seen.

## The code

From [Neuron.java](src/main/java/course/oneneuron/Neuron.java):

```java
/** The chance of a yes, between 0 and 1. */
public double predict(double[] inputs) {
    double sum = bias;
    for (int i = 0; i < weights.length; i++) {
        sum += weights[i] * inputs[i];
    }
    return 1 / (1 + Math.exp(-sum));
}
```

```java
/** One small step: every weight moves a little against the mistake, in proportion to its input. */
public void correct(double[] inputs, boolean truth, double rate) {
    double mistake = predict(inputs) - (truth ? 1 : 0);
    for (int i = 0; i < weights.length; i++) {
        weights[i] -= rate * mistake * inputs[i];
    }
    bias -= rate * mistake;
}
```

| File | What is in it |
| --- | --- |
| [Customer.java](src/main/java/course/oneneuron/Customer.java) | What the café knows about a guest, and whether the guest came back. |
| [Neuron.java](src/main/java/course/oneneuron/Neuron.java) | One neuron: it weighs its inputs, adds them up, and says how likely a yes is. |
| [Demo.java](src/main/java/course/oneneuron/Demo.java) | A café wants to know who will come back, and lets one neuron find it out. |
| [DemoTest.java](src/test/java/course/oneneuron/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [NeuronTest.java](src/test/java/course/oneneuron/NeuronTest.java) | One neuron: what it says before learning, how one step changes it, and what it can and cannot learn. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Giving it numbers of very different sizes | Bring them to a similar size first. Here, visits are divided by ten |
| Believing the hundred percent | With twelve examples, nobody can be so sure. More data and fewer rounds make it more modest |
| Steps that are too large | The weights jump back and forth. Try a smaller rate |

## When to use it, and when not

- **Yes:** Yes or no questions about a few numbers, when you also want to know why
- **No:** Anything where two inputs only count together: that needs a small network
- **No:** Pictures and texts

## Try it yourself

1. What does the neuron say to a guest with no visits and no complaint?

   <details><summary>Answer</summary>

   Only the bias is left: minus 8.5. That is a chance of almost zero.

   </details>

2. Why does the weight of the complaint not move in the first step?

   <details><summary>Answer</summary>

   Ana did not complain. Her input is zero, and whatever is multiplied by zero has no share in the mistake.

   </details>

3. Train with only ten rounds. What happens to Mia's hundred percent?

   <details><summary>Answer</summary>

   It becomes smaller. The weights had less time to grow, so the neuron is less sure.

   </details>

## Sources

- The guests are invented. The method is logistic regression, trained one example at a time.

---

How it works inside. [All projects](../../index.md)
