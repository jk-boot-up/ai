# Prompts

**The same model sorts one letter correctly, or eleven of twelve. The only difference is what you tell it, and only counting shows what helps.**

![explaining did not help, showing did](docs/images/count-do-not-guess.svg)

A prompt is the instruction for a model. Good ones look so simple that people believe they can write them by feeling.

Here, an online shop has its letters sorted. Four instructions are tried on the same twelve letters, and the results are counted. One of them is longer and more careful than the one before, and helps nothing at all.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Prompts](../../../ai-python/13-ai-engineering/02-prompts/README.md), also as [an animation](../../../ai-python/13-ai-engineering/02-prompts/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **prompt** | the instruction and the text that a model gets |
| **few-shot, or examples** | showing solved examples in the prompt |
| **zero-shot** | only describing the task, without examples |
| **test set** | letters with known answers, to count how many are right |
| **parsing** | making something that a program can use out of a text |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Right, of twelve | 11, with examples | 5, with a clear task | 1, with a vague wish |
| Cost of one letter | few words of instructions | grows with the instructions, which are read every time | a long chat as an answer |
| Time to improve a prompt | minutes, with a test | hours, by feeling | never finished |

The simple rival is a list of words: whoever writes broken goes to damage. The book in the rain, and the table that wobbles, show where such a list ends.

## The code

From [Sorter.java](src/main/java/course/prompts/Sorter.java):

```java
/** The department, or "unusable" if the program cannot do anything with the answer. */
public String sort(String letter) {
    String said = raw(letter).toLowerCase(Locale.ROOT);
    List<String> named = DEPARTMENTS.stream().filter(said::contains).toList();
    return named.size() == 1 ? named.getFirst() : "unusable";      // "Answer: damaged." is fine, two departments at once are not
}
```

```java
/** How many letters go to the right place, and how many answers are unusable. */
public int[] test(List<Letter> letters) {
    int right = 0, unusable = 0;
    for (Letter letter : letters) {
        String department = sort(letter.text());
        right += department.equals(letter.department()) ? 1 : 0;
        unusable += department.equals("unusable") ? 1 : 0;
    }
    return new int[] {right, unusable};
}
```

| File | What is in it |
| --- | --- |
| [Letters.java](src/main/java/course/prompts/Letters.java) | Letters to an online shop, sorted by a person. They are invented. |
| [Sorter.java](src/main/java/course/prompts/Sorter.java) | Sends letters to the right department, with instructions that can be exchanged and compared. |
| [Demo.java](src/main/java/course/prompts/Demo.java) | An online shop sorts its letters. The model stays the same, and only the instructions become better. |
| [DemoTest.java](src/test/java/course/prompts/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [SorterTest.java](src/test/java/course/prompts/SorterTest.java) | Reading the answers of the model, and counting how many are right. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trying a prompt on one letter only | One letter proves nothing. Count on a dozen at least, better on a hundred |
| Believing that longer is better | The careful explanation did not help this model at all |
| Using the test letters as examples | Then the model has seen the answers |
| Expecting exactly one word | Read generously, but never guess: two departments at once are no answer |

## When to use it, and when not

- **Yes:** Before you think about training or a bigger model: improve the prompt first
- **No:** When a simple rule in Java does the job, for example a word in the subject line

## Try it yourself

1. The table that wobbles is still sorted wrongly. How would you help?

   <details><summary>Answer</summary>

   With one more example of something that is not quite right, but not the table itself. Then count again: nothing else may get worse.

   </details>

2. Why are the examples no letters of the test?

   <details><summary>Answer</summary>

   Otherwise the model could copy the answer, and the number would say nothing.

   </details>

3. The examples make each call longer. When is that a problem?

   <details><summary>Answer</summary>

   With paid models and many letters, because the instructions are read and paid for each time.

   </details>

## Sources

- The letters are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its answers are counted as they came. A larger model needs less help.

---

Talking to models. [All projects](../../index.md)
