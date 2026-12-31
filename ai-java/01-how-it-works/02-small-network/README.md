# A Small Network in Java

**A coupon helps, a letter helps, and both together annoy people. One neuron never understands that. Three more in between do.**

![three remarks, and one that decides](docs/images/company-in-between.svg)

One neuron adds up what speaks for something and what speaks against it. It fails as soon as two things mean something else together than alone.

A few neurons in between solve this. The clever part is how they learn: the mistake at the end is sent backwards, and every neuron gets its share of the blame. This is called backpropagation, and here it is in about fifteen lines of plain Java.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Backpropagation](../../../ai-python/05-neural-networks/03-backpropagation/README.md), also as [an animation](../../../ai-python/05-neural-networks/03-backpropagation/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 80 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **hidden layer** | the neurons between the inputs and the answer |
| **backpropagation** | sending the mistake backwards, so that every weight knows its share |
| **blame, or gradient** | how much, and in which direction, a number has contributed to the mistake |
| **seed** | the starting number for chance, so that a run can be repeated |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one step, w weights | O(w) | O(w) | O(w) |
| Rounds until it is learned | some hundreds | one to five thousand | never, from an unlucky start |
| Space | O(w) | O(w) | O(w) |
| Success with two neurons in between |  | 44 of 50 starts |  |
| Success with three |  | 50 of 50 starts |  |

The simple rival is one neuron. It stays at fifty percent for ever, however long it learns.

## The code

From [Network.java](src/main/java/course/smallnetwork/Network.java):

```java
/** The chance of a yes. */
public double predict(double[] inputs) {
    return weigh(output, middle(inputs));
}
```

```java
/** Forwards for the answer, then backwards for the blame. Returns the blame of each hidden neuron. */
public double[] correct(double[] inputs, double truth, double rate) {
    double[] said = middle(inputs);
    double mistake = weigh(output, said) - truth;
    double[] blame = new double[hidden.length];
    for (int h = 0; h < hidden.length; h++) {
        blame[h] = mistake * output[h] * said[h] * (1 - said[h]);     // through its weight, and through its curve
    }
    for (int h = 0; h < hidden.length; h++) {
        output[h] -= rate * mistake * said[h];
        for (int i = 0; i < inputs.length; i++) {
            hidden[h][i] -= rate * blame[h] * inputs[i];
        }
        hidden[h][inputs.length] -= rate * blame[h];
    }
    output[hidden.length] -= rate * mistake;
    return blame;
}
```

```java
/** The slope of the surprise for one hidden weight, measured by moving it a tiny bit both ways. */
public double measuredSlope(int neuron, int weight, double[] inputs, double truth) {
    double before = hidden[neuron][weight], tiny = 1e-5;
    hidden[neuron][weight] = before + tiny;
    double up = surprise(inputs, truth);
    hidden[neuron][weight] = before - tiny;
    double down = surprise(inputs, truth);
    hidden[neuron][weight] = before;
    return (up - down) / (2 * tiny);
}
```

| File | What is in it |
| --- | --- |
| [Network.java](src/main/java/course/smallnetwork/Network.java) | A network with one hidden layer: some neurons look at the inputs, and one neuron looks at them. |
| [Demo.java](src/main/java/course/smallnetwork/Demo.java) | A shop sends a coupon, a letter, or both. One neuron cannot understand the customers, but a small network can. |
| [DemoTest.java](src/test/java/course/smallnetwork/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [NetworkTest.java](src/test/java/course/smallnetwork/NetworkTest.java) | The network: the calculated slopes are the measured ones, and it learns what one neuron cannot. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Starting with all weights at zero | Then all hidden neurons get the same blame and stay twins for ever. Start with different small numbers |
| Trusting your own backward step | Compare it with a measured slope, as the test does. A wrong sign often still learns a little |
| As few neurons as possible | It could work, but it often gets stuck. A few more make learning easier |

## When to use it, and when not

- **Yes:** To understand what happens inside every network, however large
- **Yes:** Very small tasks, where a library would be too much
- **No:** Real training: in Python, libraries calculate the backward step by themselves, and on graphics chips

## Try it yourself

1. How many adjustable numbers does a network with two inputs and eight hidden neurons have?

   <details><summary>Answer</summary>

   Each hidden one has two weights and a bias: 24. The last one has eight weights and a bias: 9. Together 33.

   </details>

2. Give the network a third input: has the customer bought before? What has to change in the class?

   <details><summary>Answer</summary>

   Nothing. Only the first number of the constructor and the examples.

   </details>

3. Why must the blame be calculated before the weights are changed?

   <details><summary>Answer</summary>

   It is the blame for the answer that was given with the old weights. With half of them new, it would belong to neither.

   </details>

## Sources

- The customers are invented. The puzzle is the classic "one or the other, but not both". The backward step: Rumelhart, Hinton and Williams, 1986.

---

How it works inside. [All projects](../../index.md)
