# The Next Word in Java

**A language model guesses the next word, again and again. A tiny one, made of nothing but counting, shows what that means.**

![chances for the next word](docs/images/nothing-but-counting.svg)

Every chat assistant does one thing: it guesses the next word, writes it down, and guesses again. Everything else grows out of that.

Here is the smallest model that does it. It reads a hundred and fifty sentences from a cookbook, counts which word followed which, and then writes recipes of its own. Its mistakes explain a lot about the large ones.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Text to Numbers](../../../ai-python/07-sequences/01-text-to-numbers-v1/README.md), also as [an animation](../../../ai-python/07-sequences/01-text-to-numbers-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 80 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **language model** | a program that says how likely each next word is |
| **context** | the words that the model looks back at |
| **temperature, here called warmth** | how daring the choice is: cold takes the favourite, warm also takes others |
| **training text** | what the model has read |
| **test text** | sentences that it has never seen, to find out what it really knows |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to read n words | O(n) | O(n) | O(n) |
| Time to guess, c choices | O(1), if one word is possible | O(c log c) | O(c log c), and nothing to say if the words are new |
| Space | O(different words) | grows with every word it looks back | one entry for each place in the text |
| First guess right on new sentences | 71%, two words back | 65%, one word back | 9%, without looking back |

The simple rival always says the most common word. It looks back at nothing, and is right in nine percent of the places.

## The code

From [NextWord.java](src/main/java/course/nextword/NextWord.java):

```java
/** Reads sentences, and counts for every place in them which word comes next. */
public void read(List<String> sentences) {
    for (String sentence : sentences) {
        List<String> words = start();
        for (String word : (sentence + " " + END).split(" ")) {
            counts.computeIfAbsent(end(words), k -> new TreeMap<>()).merge(word, 1, Integer::sum);
            words.add(word);
        }
    }
}
```

```java
/** The chance of each word that can come next, the most likely first. Empty if it has never seen these words. */
public List<Map.Entry<String, Double>> next(List<String> words) {
    List<String> all = start();
    all.addAll(words);
    Map<String, Integer> seen = counts.getOrDefault(end(all), Map.of());
    double total = seen.values().stream().mapToInt(Integer::intValue).sum();
    return seen.entrySet().stream()
            .map(e -> Map.entry(e.getKey(), e.getValue() / total))
            .sorted(Comparator.comparing((Map.Entry<String, Double> e) -> -e.getValue()).thenComparing(Map.Entry::getKey))
            .toList();
}
```

```java
static String choose(List<Map.Entry<String, Double>> choices, double warmth, Random random) {
    if (warmth == 0) {
        return choices.getFirst().getKey();
    }
    double[] share = choices.stream().mapToDouble(c -> Math.pow(c.getValue(), 1 / warmth)).toArray();
    double ball = random.nextDouble() * Arrays.stream(share).sum();
    for (int i = 0; i < share.length; i++) {
        ball -= share[i];
        if (ball < 0) {
            return choices.get(i).getKey();
        }
    }
    return choices.getLast().getKey();
}
```

| File | What is in it |
| --- | --- |
| [NextWord.java](src/main/java/course/nextword/NextWord.java) | A tiny language model: it counts which word followed which words, and nothing else. |
| [Recipes.java](src/main/java/course/nextword/Recipes.java) | Many short sentences from an invented cookbook. They are put together by chance, so that the project needs no download. |
| [Demo.java](src/main/java/course/nextword/Demo.java) | A cookbook of short sentences teaches a tiny model to write recipes, word by word. |
| [DemoTest.java](src/test/java/course/nextword/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [NextWordTest.java](src/test/java/course/nextword/NextWordTest.java) | The tiny language model: counting, choosing, writing and testing. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Testing with the sentences that it has read | It knows them by heart. Keep some aside that it never sees |
| Always taking the most likely word | The text goes round in circles. Allow a little chance |
| Making the memory longer and longer | New sentences then no longer match anything. Networks solve that, because they also know similar words |

## When to use it, and when not

- **Yes:** To understand what a language model does
- **Yes:** Suggestions while typing, in a small and closed field
- **No:** Everything where the sense of a sentence matters

## Try it yourself

1. Which word always follows "wooden" in this cookbook?

   <details><summary>Answer</summary>

   Spoon, in one hundred percent of the cases. It has never seen anything else.

   </details>

2. Why does the model that looks back four words sometimes have no idea?

   <details><summary>Answer</summary>

   It has never read exactly these four words in this order. For it, similar is not enough.

   </details>

3. Read all two hundred sentences, and test with the last fifty again. What do you expect?

   <details><summary>Answer</summary>

   Far better numbers, and they are worthless: the model has seen the answers.

   </details>

## Sources

- The sentences are invented and put together by chance. The idea of counting the next word: Claude Shannon, 1948.

---

How it works inside. [All projects](../../index.md)
