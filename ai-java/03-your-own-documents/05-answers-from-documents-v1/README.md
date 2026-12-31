# Answers from Documents

**Without the handbook, the model invents 28 days of holiday. With the right page in front of it, it says 27, and where that is written.**

![the right page, without a single common word](docs/images/first-look-it-up.svg)

A language model does not know your company. It has never read your handbook, and still answers every question about it, friendly and invented.

The way out is simple: look up the right page first, put it in front of the model, and only then let it answer. This is called retrieval augmented generation, or RAG. Here, it is built in plain Java, from the search by meaning and one call to a model.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Answers from Documents](../../../ai-python/13-ai-engineering/07-answers-from-documents-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/07-answers-from-documents-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **RAG** | short for retrieval augmented generation: look it up first, then answer |
| **retrieval** | looking up the pieces that fit |
| **grounding** | the answer is based on a text that can be checked |
| **source** | the page where it is written |
| **hallucination** | an invented fact that sounds right |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One question to n pages | O(n) comparisons, and no call to the large model, if no page fits | O(n), and one call | O(n), and a long wait for the answer |
| What the model reads | one page | two pages | never the whole handbook |
| The answer | right, with its page | right, but too long | wrong, because the wrong page was found |

The simple rival is to give the whole handbook to the model with each question. For seven short pages, that would even work. For seven hundred, it is too expensive or too long.

## The code

From [Assistant.java](src/main/java/course/answersfromdocuments/Assistant.java):

```java
public Answer ask(String question) throws IOException, InterruptedException {
    List<Page> found = lookUp(question, 2).stream().filter(n -> n.similarity() >= enough).map(Near::page).toList();
    if (found.isEmpty()) {
        return new Answer(NOTHING, List.of());                     // the model is not even asked
    }
    return new Answer(models.write(prompt(found), question), found);
}
```

```java
/** The pages that lie nearest to the question. */
List<Near> lookUp(String question, int count) throws IOException, InterruptedException {
    float[] place = models.places(List.of(question))[0];
    return IntStream.range(0, places.length).mapToObj(i -> new Near(pages.get(i), product(place, places[i])))
            .sorted(Comparator.comparingDouble(Near::similarity).reversed()).limit(count).toList();
}
```

```java
static String prompt(List<Page> found) {
    return RULES + found.stream().map(p -> "Page %d, %s: %s".formatted(p.number(), p.title(), p.text())).collect(Collectors.joining("\n"));
}
```

| File | What is in it |
| --- | --- |
| [Assistant.java](src/main/java/course/answersfromdocuments/Assistant.java) | Looks up the right pages first, and only then lets the model write an answer. |
| [Handbook.java](src/main/java/course/answersfromdocuments/Handbook.java) | The staff handbook of an invented company. |
| [Ollama.java](src/main/java/course/answersfromdocuments/Ollama.java) | Both models on this computer: one knows the map of meanings, and the other one writes. |
| [Demo.java](src/main/java/course/answersfromdocuments/Demo.java) | The staff handbook answers questions, and names the page. |
| [AssistantTest.java](src/test/java/course/answersfromdocuments/AssistantTest.java) | Looking up and answering, with the recorded answers of the real models. |
| [DemoTest.java](src/test/java/course/answersfromdocuments/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Not allowing it to say no | Tell the model exactly what to write when the answer is not on the pages |
| Hiding the source | Name the page. Then people can check it, and they will trust it more |
| Blaming the model for everything | Look at the pages that were found first. If the right one is missing, no model can help |
| Showing pages to people who may not see them | Filter by rights before the search |

## When to use it, and when not

- **Yes:** Questions about your own texts: handbooks, contracts, notes
- **Yes:** Facts that change often: replace the page, and the answer changes
- **No:** Questions about everything at once, such as: how many pages mention money?
- **No:** When a simple search that shows the page is enough

## Try it yourself

1. The rule for dogs changes. What do you have to do?

   <details><summary>Answer</summary>

   Replace the page, and put it on the map again. The model stays as it is, nothing has to be trained.

   </details>

2. How do you find out whether a wrong answer was the fault of the search or of the model?

   <details><summary>Answer</summary>

   Look at the pages that were found. If the answer is on one of them, it was the model. If not, it was the search.

   </details>

3. Why is the model not asked at all when no page is near enough?

   <details><summary>Answer</summary>

   It saves a call, and it cannot invent anything. But the limit must be low, because good pages often have small numbers, too.

   </details>

## Sources

- The company and its handbook are invented. The map of meanings comes from all-MiniLM, and the answers from Qwen3, both run by Ollama. They are quoted as they came.

## The same, written in another way

- [05-answers-from-documents-v2](../05-answers-from-documents-v2): with a library
- [05-answers-from-documents-v3](../05-answers-from-documents-v3): with Spring AI

---

Answers from your own documents. [All projects](../../index.md)
