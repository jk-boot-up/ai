# Tool Use with LangChain4j

**A note above a Java method is enough, and the model may ask for it. This time there is a tool for the whole bill, and the total is right.**

![do not ask for care, build a better tool](docs/images/a-tool-for-the-whole-bill.svg)

By hand, each tool needed a description, a check and a call. LangChain4j makes all of this from a note above an ordinary Java method.

That leaves time for the more important question: which tools should there be? A better tool solves the problem on which the model had failed before, the sum at the end.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Tool Use](../../../ai-python/14-agents/01-tool-use-v1/README.md), also as [an animation](../../../ai-python/14-agents/01-tool-use-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **@Tool** | the note above a method that the model may ask for |
| **tool specification** | the description that the library makes from it |
| **enum** | a fixed list of values, in Java a type of its own |
| **round trip** | a wish and its result, once there and back |
| **compiler flag** | a setting for the Java compiler, here to keep the names of parameters |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Round trips for one question | none, if no tool is needed | one | four, then the library stops it |
| Your own code for a tool | one note | a note, and a list of values | a small record for complicated input |
| The total | right, because Java adds up | right | wrong, if you only offer single prices |

The simple rival is the plain Java form. It has about a hundred lines, and shows you every message. With two tools, you can live with it. With twenty, you want the library.

## The code

From [ShopTools.java](src/main/java/course/tooluse/ShopTools.java):

```java
@Tool("The bill for a shopping list: every line, and the total")
public String bill(List<Line> lines) {
    String each = lines.stream().map(l -> l.pieces() + " x " + l.article().name).collect(Collectors.joining(", "));
    return note("bill " + each, each + ": " + stock.total(lines.stream().collect(Collectors.toMap(l -> l.article().name, Line::pieces, Integer::sum))) + " euros in total");
}
```

```java
@Tool("How many pieces of an article are in the shop")
public String count(Article article) {
    return note("count " + article, stock.count(article.name));
}
```

From [Helper.java](src/main/java/course/tooluse/Helper.java):

```java
/** The helper of the garden shop. */
public interface Helper {

    @SystemMessage("You help in a garden shop. Use the tools for everything about stock and prices. Answer in one short sentence.")
    String ask(String question);
}
```

| File | What is in it |
| --- | --- |
| [Helper.java](src/main/java/course/tooluse/Helper.java) | The helper of the garden shop. |
| [ShopTools.java](src/main/java/course/tooluse/ShopTools.java) | Opens some methods of the stock to the model. LangChain4j reads the notes above them, and writes the descriptions. |
| [Stock.java](src/main/java/course/tooluse/Stock.java) | The stock of a garden shop. Ordinary Java, without any idea of language models. |
| [Demo.java](src/main/java/course/tooluse/Demo.java) | The garden shop again. A note above a Java method is enough, and the model may ask for it. |
| [DemoTest.java](src/test/java/course/tooluse/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [HelperTest.java](src/test/java/course/tooluse/HelperTest.java) | The library calls the methods, and a pretended model asks for them. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Parameters called arg0 | Java forgets their names when compiling. Switch on the flag for it, or write the name in a note |
| A limit that is too short | The thinking counts as well. Ours once used up everything, and the answer was empty |
| No limit for the round trips | A model that keeps asking would run for ever. Set a maximum |
| Too many tools at once | With twenty of them, a small model gets confused. Offer only the ones that fit |

## When to use it, and when not

- **Yes:** Java applications whose methods already exist
- **Yes:** Several tools, or input with lists
- **No:** Tools that change something important, without a person who agrees

## Try it yourself

1. Add a tool that says when a sold-out article will be back. What do you need?

   <details><summary>Answer</summary>

   A method in the stock, and a method with a note in the class with the tools. Nothing else has to change.

   </details>

2. Why is the list of articles an enum, and what happens when the shop gets new articles every day?

   <details><summary>Answer</summary>

   So the model can only choose what exists. With articles that change, the list has to be built while the program runs, or the tool answers with the known names.

   </details>

3. Why is there a test with a model that never stops?

   <details><summary>Answer</summary>

   Because it happens. The test makes sure that the limit really works.

   </details>

## Sources

- LangChain4j, docs.langchain4j.dev. The shop is invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its wishes and answers are quoted as they came.

## The same, written in another way

- [01-tool-use-v1](../01-tool-use-v1): plain Java

---

Agents. [All projects](../../index.md)
