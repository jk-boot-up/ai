# Evaluation

**One question says that the new version is wonderful. Twenty-four questions say that it is a little better, and in two places worse. Which one do you believe?**

![small exams mostly show chance](docs/images/what-if-it-was-only-luck.svg)

With ordinary programs, a test is green or red. With language models, some answers are right and others are wrong, and each change moves both. So you cannot simply look whether it works. You have to count.

This project compares two versions of the handbook assistant with the same exam. It shows how easily a small exam deceives, and what happens when a model corrects the exam.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Evaluation](../../../ai-python/13-ai-engineering/11-evaluation-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/11-evaluation-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **evaluation, or eval** | an exam for a program that contains a model |
| **test set** | questions with known answers |
| **regression** | something that worked before, and is wrong now |
| **bootstrap** | drawing small exams from a large one, to see how much is chance |
| **model as a judge** | a language model corrects the answers of another one |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One exam with q questions and two versions | 2 q calls to the model | 2 q calls | 2 q calls, and as many again for a judge |
| Drawing t small exams of size s | O(t s), and no call at all | O(t s) | O(t s) |
| What the result is worth | clear, with a large lead or many questions | a tendency | pure chance, with three questions |

The simple rival is to try it a few times, and to have a good feeling. Everybody does that. It is fine to find ideas, and useless to decide.

## The code

From [Exam.java](src/main/java/course/evaluation/Exam.java):

```java
/** Draws small exams at random from the large one. How often does the new version look better, equal, or worse? */
static int[] smallExams(boolean[] old, boolean[] fresh, int size, int times, long seed) {
    var random = new Random(seed);
    var result = new int[3];
    for (int t = 0; t < times; t++) {
        int difference = 0;
        for (int i = 0; i < size; i++) {
            int q = random.nextInt(old.length);
            difference += (fresh[q] ? 1 : 0) - (old[q] ? 1 : 0);
        }
        result[difference > 0 ? 0 : difference == 0 ? 1 : 2]++;
    }
    return result;
}
```

```java
/** The questions where the first one is right, and the second one is wrong. */
static List<String> only(boolean[] first, boolean[] second) {
    var questions = List.copyOf(new java.util.ArrayList<>(QUESTIONS.keySet()));
    return java.util.stream.IntStream.range(0, first.length).filter(i -> first[i] && !second[i]).mapToObj(questions::get).toList();
}
```

From [Assistant.java](src/main/java/course/evaluation/Assistant.java):

```java
/** The new version: the pages next to the rules, and the question alone. */
public String fresh(String question) {
    return model.chat(SystemMessage.from(RULES + "\n\n" + lookUp(question)), UserMessage.from(question)).aiMessage().text().strip();
}
```

| File | What is in it |
| --- | --- |
| [Assistant.java](src/main/java/course/evaluation/Assistant.java) | The assistant with the staff handbook, in an old and a new version. Only the place of the pages is different. |
| [Exam.java](src/main/java/course/evaluation/Exam.java) | Questions with known answers, and the arithmetic to compare two versions fairly. |
| [Handbook.java](src/main/java/course/evaluation/Handbook.java) | The staff handbook of an invented company. |
| [Demo.java](src/main/java/course/evaluation/Demo.java) | Somebody says that the new version of the assistant is better. Is it? |
| [DemoTest.java](src/test/java/course/evaluation/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [ExamTest.java](src/test/java/course/evaluation/ExamTest.java) | The arithmetic of the comparison. No model is needed for that. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trying the one question that you have just repaired | Of course it is right now. Look at all the others |
| Only reporting the total | Two more in total can mean four better and two worse. Read those two |
| Trusting a model as the teacher without checking the teacher | Compare it with your own marks first |
| Never asking what should get a no | Without such questions, an assistant that invents everything looks perfect |

## When to use it, and when not

- **Yes:** Before each change of a prompt, a model or a search
- **Yes:** Automatically, before each new release
- **No:** Do not wait until you have a hundred questions. Ten today are better than a hundred next year

## Try it yourself

1. Would you release the new version?

   <details><summary>Answer</summary>

   It is a little better, but not safely so. Collect more questions, and look at the two that got worse. If those are important ones, wait.

   </details>

2. Where do good questions for an exam come from?

   <details><summary>Answer</summary>

   From real users, above all from those who were not satisfied. Each complaint is a new question.

   </details>

3. The model as a teacher was far too strict. How could you still use one?

   <details><summary>Answer</summary>

   With a larger model, a clearer task and some solved examples. And then compare it with your own marks again.

   </details>

## Sources

- The handbook is invented, and the 24 questions belong to its pages. The answers come from Qwen3. All marks are given by a simple check in Java, which looks for the decisive word.

---

Answers from your own documents. [All projects](../../index.md)
