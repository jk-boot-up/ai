# Attention in Java

**The lamp does not fit into the box because it is too large. What is too large? A word finds out by looking at the others.**

![the same sentence, another question](docs/images/dividing-the-attention.svg)

The word "it" means nothing by itself. It has to look at the other words to find out what it stands for. This looking is called attention, and it is the heart of every large language model.

Here it is in about thirty lines of plain Java. The numbers for the words are set by hand, so that you can follow every step. A real model learns them.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Self-Attention](../../../ai-python/09-transformers/02-self-attention-v1/README.md), also as [an animation](../../../ai-python/09-transformers/02-self-attention-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **attention** | each word looks at all words, and takes over something from those that fit |
| **query** | the question that a word asks |
| **key** | the label that a word shows |
| **value** | the content that it passes on |
| **softmax** | turns any scores into shares that add up to one hundred percent |
| **mask** | stops a word from looking at words that come later |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words with k numbers each | O(n · k), for one word only | O(n² · k) | O(n² · k) |
| Space for the looks | O(n) | O(n²) | O(n²) |
| Quality | one label fits clearly best | a mixture of several | all fit equally: a blurred average |

The simple rival takes the nearest thing before "it". That would always be the box, and it is wrong in half of the cases.

## The code

From [Attention.java](src/main/java/course/attention/Attention.java):

```java
/** Turns any scores into shares that add up to one. */
public static double[] shares(double[] scores) {
    double highest = Arrays.stream(scores).max().orElseThrow();     // keeps the numbers small, and changes no share
    double[] grown = Arrays.stream(scores).map(s -> Math.exp(s - highest)).toArray();
    double sum = Arrays.stream(grown).sum();
    return Arrays.stream(grown).map(g -> g / sum).toArray();
}
```

```java
/** For every word: how much it looks at each word. With onlyBack, no word sees the ones that come after it. */
public static double[][] looks(double[][] questions, double[][] labels, boolean onlyBack) {
    int n = questions.length;
    double calm = Math.sqrt(labels[0].length);                      // long lists would give huge scores
    double[][] looks = new double[n][n];
    for (int i = 0; i < n; i++) {
        double[] scores = new double[n];
        for (int j = 0; j < n; j++) {
            scores[j] = onlyBack && j > i ? Double.NEGATIVE_INFINITY : dot(questions[i], labels[j]) / calm;
        }
        looks[i] = shares(scores);
    }
    return looks;
}
```

```java
/** What each word knows afterwards: a mixture of all contents, in proportion to how much it looked at them. */
public static double[][] mix(double[][] looks, double[][] contents) {
    double[][] out = new double[looks.length][contents[0].length];
    for (int i = 0; i < looks.length; i++) {
        for (int j = 0; j < contents.length; j++) {
            for (int k = 0; k < contents[j].length; k++) {
                out[i][k] += looks[i][j] * contents[j][k];
            }
        }
    }
    return out;
}
```

| File | What is in it |
| --- | --- |
| [Attention.java](src/main/java/course/attention/Attention.java) | Attention: every word asks a question, every word shows a label, and good matches pass on what they know. |
| [Demo.java](src/main/java/course/attention/Demo.java) | What does "it" mean? The word finds out by itself, by looking at the other words. |
| [AttentionTest.java](src/test/java/course/attention/AttentionTest.java) | Attention: shares that add up, no looking ahead, and the right meaning of "it". |
| [DemoTest.java](src/test/java/course/attention/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting to divide by the square root of the length | With long lists, the scores become huge, one word gets everything, and nothing more can be learned |
| Calculating the shares without taking away the highest score first | The numbers become too large for the computer, and the result is not a number |
| Thinking that attention knows the order of the words | It does not. Real models add the position to each word |

## When to use it, and when not

- **Yes:** To understand what large models do, and why long texts are so expensive
- **No:** As a real model in Java: load a finished one instead, or call a service

## Try it yourself

1. How many looks does a text of two thousand words need?

   <details><summary>Answer</summary>

   Four million. Twice as long means four times as much.

   </details>

2. What happens if a word asks a question of zeros only?

   <details><summary>Answer</summary>

   Everything fits equally, and it looks at all words with the same share.

   </details>

3. Swap lamp and box in the sentence. Does the answer change?

   <details><summary>Answer</summary>

   No. The labels have moved along, and the positions play no part here.

   </details>

## Sources

- Vaswani and others, *Attention Is All You Need*, 2017. The riddle follows the examples of Hector Levesque's Winograd schemas.

---

How it works inside. [All projects](../../index.md)
