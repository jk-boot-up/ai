# Saving Calls

**A swimming pool gets the same questions every day. Remembering the answers saves money, until somebody is sent to a closed door on Sunday.**

![the wrong pair is nearer than the right one](docs/images/saturday-is-not-sunday.svg)

Every call to a model costs time, and often money. Many questions come again and again. So it makes sense to remember the answers, in a cache.

The simple form recognises the same question. The clever form also recognises similar questions, with a map of meanings. It saves much more, and it can give a wrong answer that sounds perfectly right. This project measures both.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Saving Calls](../../../ai-python/13-ai-engineering/12-saving-calls-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/12-saving-calls-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **cache** | a memory for results that are needed again |
| **hit** | the answer was already there |
| **embedding** | a place on a map of meanings, as a list of numbers |
| **semantic cache** | a cache that also recognises similar questions |
| **threshold** | from here on, similar is similar enough |
| **least recently used** | when space runs out, whatever was not needed for the longest time goes |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| A question that is known | O(1), without any model | O(1) | O(1) |
| Finding a similar one among n | O(n), after a call to a small model | O(n) | O(n), and then the large model has to be asked as well |
| Damage of a hit | none, with the same question | none, if the facts have not changed | a wrong answer, with a similar question |

The simple rival is a page with prices and opening hours. The most frequent questions of a week show what belongs on it.

## The code

From [SameQuestion.java](src/main/java/course/savingcalls/SameQuestion.java):

```java
@Override
public synchronized String to(String question) {
    String key = plain(question);
    String answer = known.get(key);
    if (answer != null) {
        saved++;
        return answer;
    }
    answer = behind.to(question);
    known.put(key, answer);
    return answer;
}
```

From [SimilarQuestion.java](src/main/java/course/savingcalls/SimilarQuestion.java):

```java
@Override
public String to(String question) {
    Embedding place = map.embed(question).content();
    Near near = nearest(place);
    if (near != null && near.similarity() >= enough) {
        saved++;
        return near.known().answer();
    }
    String answer = behind.to(question);
    all.add(new Known(question, place, answer));
    return answer;
}
```

| File | What is in it |
| --- | --- |
| [Answers.java](src/main/java/course/savingcalls/Answers.java) | Somebody who answers questions: a model, or a memory in front of it. |
| [SameQuestion.java](src/main/java/course/savingcalls/SameQuestion.java) | Remembers the answers to the last questions, and only asks when a question is new. |
| [SimilarQuestion.java](src/main/java/course/savingcalls/SimilarQuestion.java) | Also recognises questions that mean nearly the same. How near is near enough is a dangerous choice. |
| [Demo.java](src/main/java/course/savingcalls/Demo.java) | A swimming pool gets the same questions every day, and does not want to pay for the same answers every day. |
| [DemoTest.java](src/test/java/course/savingcalls/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [SavingTest.java](src/test/java/course/savingcalls/SavingTest.java) | Both memories, with a pretended model that notes when it is asked. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Setting the limit by feeling | Here, no limit was right. Collect pairs of questions that are similar and different, and measure |
| One memory for all customers | The answer to a personal question must never reach somebody else |
| Remembering for ever | When the price changes, the old answers have to go. Give them a lifetime, or clear the memory |
| Saving errors | Otherwise a short fault becomes a permanent one |

## When to use it, and when not

- **Yes:** Many people who ask the same things
- **Yes:** Tests and development: every repetition is free
- **No:** Personal conversations
- **No:** Questions where one word changes everything, unless you only use the simple form

## Try it yourself

1. The price of a ticket goes up. What has to happen to the memory?

   <details><summary>Answer</summary>

   It has to be cleared. An easy way is to make the facts part of the key: new facts, new key.

   </details>

2. How could the similar form be made safer for days of the week?

   <details><summary>Answer</summary>

   Compare the days and numbers in both questions with ordinary Java. If they differ, it is no hit.

   </details>

3. Why is the answer kept, and not only the question?

   <details><summary>Answer</summary>

   The answer is what is expensive.

   </details>

## Sources

- The questions and the pool are invented. The language model is Qwen3, and the map of meanings comes from all-MiniLM, both run by Ollama. The similarities are measured.

---

Talking to models. [All projects](../../index.md)
