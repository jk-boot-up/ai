# Choosing a Model

**A word list, a tiny model and a language model apply for the same job. All take the same exam, and the biggest one does not win.**

![the biggest one does not win](docs/images/the-same-exam-for-everybody.svg)

Which model should you take? The honest answer is: the smallest one that does your job. To know which one that is, you need an exam with your own tasks, and not a table from the internet.

Here, three very different candidates sort letters to an online shop. They are compared by quality, by time and by size. And two of them can also work together.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Measuring Language Models](../../../ai-python/11-language-models/17-measuring-language-models-v1/README.md), also as [an animation](../../../ai-python/11-language-models/17-measuring-language-models-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **benchmark** | an exam for models, always with the same tasks |
| **embedding model** | a small model that only puts texts on a map of meanings |
| **latency** | how long you wait for an answer |
| **cascade** | the small one answers first, and passes on what it is unsure about |
| **confidence** | how sure a model is; it can be sure and wrong |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one letter | the word list: practically none | the tiny model: about 17 thousandths of a second | the language model: about a quarter of a second |
| With n examples | O(1), for the word list | O(n), for the nearest example | O(n) word pieces, in every prompt |
| Right, of twelve | 11 | 10 | 9 |

The simple rival is the word list. It got nine of twelve, so everything else has to be clearly better than that to be worth the trouble.

## The code

From [NearestExample.java](src/main/java/course/choosingamodel/NearestExample.java):

```java
/** It is sure if the best department is clearly nearer than the next one. */
@Override
public Choice sort(String letter) {
    Embedding place = map.embed(letter).content();
    var best = new HashMap<String, Double>();
    places.forEach((example, there) -> best.merge(example.department(), CosineSimilarity.between(place, there), Math::max));
    var order = best.entrySet().stream().sorted(Map.Entry.<String, Double>comparingByValue().reversed()).toList();
    return new Choice(order.get(0).getKey(), order.get(0).getValue() - order.get(1).getValue());
}
```

From [SmallFirst.java](src/main/java/course/choosingamodel/SmallFirst.java):

```java
@Override
public Choice sort(String letter) {
    Choice choice = small.sort(letter);
    if (choice.sure() >= sureEnough) {
        return choice;
    }
    passedOn++;
    return large.sort(letter);
}
```

| File | What is in it |
| --- | --- |
| [Candidate.java](src/main/java/course/choosingamodel/Candidate.java) | Somebody who applies for the job of sorting letters. |
| [LanguageModel.java](src/main/java/course/choosingamodel/LanguageModel.java) | A language model gets the task and the solved examples as a prompt. |
| [Letters.java](src/main/java/course/choosingamodel/Letters.java) | Letters to an online shop, sorted by a person. They are invented. |
| [NearestExample.java](src/main/java/course/choosingamodel/NearestExample.java) | A tiny model puts texts on a map of meanings. The nearest solved example decides. |
| [SmallFirst.java](src/main/java/course/choosingamodel/SmallFirst.java) | The cheap candidate answers. Only when it is unsure, the expensive one is asked. |
| [WordList.java](src/main/java/course/choosingamodel/WordList.java) | Looks for certain words. No model at all. |
| [Demo.java](src/main/java/course/choosingamodel/Demo.java) | Three candidates apply for the job of sorting letters. All take the same exam. |
| [CandidateTest.java](src/test/java/course/choosingamodel/CandidateTest.java) | The candidates, and how two of them work together. |
| [DemoTest.java](src/test/java/course/choosingamodel/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Taking the biggest model to be on the safe side | For this job, it was slower, bigger and not better |
| Trusting somebody else's exam | Their tasks are not your tasks. A dozen of your own letters say more |
| Seeing a winner in one letter of difference | Eleven and ten of twelve is nearly a draw. Before a big decision, take a hundred or more |
| Forgetting the other questions | May the data leave the house, what is the licence, who runs it? |

## When to use it, and when not

- **Yes:** Before each new project with a model
- **Yes:** Whenever a new model comes out: repeat the exam
- **No:** When a rule already solves the job completely

## Try it yourself

1. For which job would the tiny model fail completely?

   <details><summary>Answer</summary>

   For everything where text has to be written. It only knows places on a map.

   </details>

2. Letters now arrive in Spanish, too. What do you do first?

   <details><summary>Answer</summary>

   Put Spanish letters into the exam, and repeat it. The tiny model has mostly learned English.

   </details>

3. With a stricter limit, the two together became worse. Why?

   <details><summary>Answer</summary>

   More letters were passed on to a model that is not better at this job. Passing on only helps if the other one knows more.

   </details>

## Sources

- The letters are invented. The small model is all-MiniLM, and the language model is Qwen3 with 1.7 billion numbers, both run by Ollama. The times were measured once, on a computer with 8 GB, and will be different on yours.

---

Talking to models. [All projects](../../index.md)
