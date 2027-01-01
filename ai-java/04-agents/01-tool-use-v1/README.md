# Tool Use

**The model says that there are no rakes, although twelve are in the shop. Then it may ask a Java method, and suddenly it knows. But it should not add up.**

![the model only asks, and Java does it](docs/images/it-writes-a-wish.svg)

A language model can only write text. It cannot look into your stock, and it is bad at arithmetic. But it can write down what it would like to know. Your program reads this wish, calls one of its methods, and gives the result back.

That is the whole secret behind assistants that do something. Here, it is built in plain Java, so that you see who really does the work.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Tool Use](../../../ai-python/14-agents/01-tool-use-v1/README.md), also as [an animation](../../../ai-python/14-agents/01-tool-use-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **tool** | a method of your program that the model may ask for |
| **tool call, or function calling** | the wish of the model, with a name and arguments |
| **arguments** | what goes into the method |
| **thinking** | the model makes notes for itself before it answers |
| **enum** | a fixed list of possible values |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls to the model for one question | one, if no tool is needed | two: the wish, and the answer | two; more steps come in the next project |
| Time on a small computer | a second, without thinking | about ten seconds, with thinking | a minute, if it thinks in circles |
| The answer | right, because Java knows it | right | wrong, if the model has to add up by itself |

The simple rival is a page that shows stock and price. It is faster and never wrong. The model is worth it when people ask in their own words.

## The code

From [Tool.java](src/main/java/course/tooluse/Tool.java):

```java
/** Calls the method, but only if everything is there and of the right kind. */
String call(JsonNode arguments) {
    for (var p : parameters.entrySet()) {
        if (!p.getValue().fits(arguments.get(p.getKey()))) {
            return "error: " + p.getKey() + " is missing, or it is not possible";
        }
    }
    return code.apply(arguments);
}
```

From [Helper.java](src/main/java/course/tooluse/Helper.java):

```java
public String ask(String question) throws IOException, InterruptedException {
    var messages = new ArrayList<Object>(List.of(Map.of("role", "system", "content", RULES), Map.of("role", "user", "content", question)));
    JsonNode message = send(messages, think);
    JsonNode wishes = message.path("tool_calls");
    if (wishes.isEmpty()) {
        return message.get("content").asText().strip();
    }
    ((ObjectNode) message).remove("thinking");
    messages.add(message);                                                   // the model has to see its own wish again
    for (JsonNode wish : wishes) {
        String name = wish.at("/function/name").asText();
        JsonNode arguments = wish.at("/function/arguments");
        String result = tools.stream().filter(t -> t.name().equals(name)).findFirst().map(t -> t.call(arguments)).orElse("error: there is no tool " + name);
        log.accept(name + " " + arguments + " -> " + result);
        messages.add(Map.of("role", "tool", "tool_name", name, "content", result));
    }
    // the hard part is done, so no more thinking: only a sentence is needed
    return send(messages, false).get("content").asText().strip();
}
```

From [Tool.java](src/main/java/course/tooluse/Tool.java):

```java
/** What goes into a parameter: a whole number, or a text from a fixed list. */
public record Parameter(String kind, List<String> choices) {

    static Parameter number() {
        return new Parameter("integer", List.of());
    }

    static Parameter oneOf(List<String> choices) {
        return new Parameter("string", choices);
    }

    Map<String, Object> form() {
        return choices.isEmpty() ? Map.of("type", kind) : Map.of("type", kind, "enum", choices);
    }

    boolean fits(JsonNode value) {
        return value != null && (kind.equals("integer") ? value.isIntegralNumber() && value.canConvertToInt() : value.isTextual() && choices.contains(value.asText()));
    }
}
```

| File | What is in it |
| --- | --- |
| [Helper.java](src/main/java/course/tooluse/Helper.java) | Answers questions, and may ask for the methods of a Java program. The model only asks. This class decides, and calls. |
| [Stock.java](src/main/java/course/tooluse/Stock.java) | The stock of a garden shop. Ordinary Java, without any idea of language models. |
| [Tool.java](src/main/java/course/tooluse/Tool.java) | A method that the model may ask for: its name, what it does, its parameters with their kinds, and the Java code behind it. |
| [Demo.java](src/main/java/course/tooluse/Demo.java) | A garden shop. The model talks to the customers, and the Java program knows the stock. |
| [DemoTest.java](src/test/java/course/tooluse/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [ToolTest.java](src/test/java/course/tooluse/ToolTest.java) | The tools by themselves, and the way there and back with a pretended model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting the model calculate | It got both prices right, and the total wrong. Give it a tool for the total |
| Trusting the arguments | They are text from outside, like a form on a website. Check every one |
| A free text where only a few values are possible | It asked for rakes, and the article is called rake. A fixed list solves that |
| Running dangerous tools without asking | Looking up is harmless. Ordering, paying and deleting need a person who agrees |

## When to use it, and when not

- **Yes:** Facts that change: stock, prices, appointments, weather
- **Yes:** Calculations, searches and everything that must be exact
- **No:** When it is always the same call: then just make it, and give the result to the model

## Try it yourself

1. Write a tool that gives the price of a whole shopping list. Why is this better than two prices?

   <details><summary>Answer</summary>

   Then the sum is made in Java. The form with the library does exactly that.

   </details>

2. The model once sent a number of pieces to the tool count, which has no such parameter. Why did nothing bad happen?

   <details><summary>Answer</summary>

   Our program only reads what it knows, and ignores the rest. That is a good habit.

   </details>

3. Which of your own methods would you never give to a model?

   <details><summary>Answer</summary>

   For example everything that deletes, pays, or sends something to other people, at least not without a person in between.

   </details>

## Sources

- The shop is invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its wishes and answers are quoted as they came. Larger models need less help.

## The same, written in another way

- [01-tool-use-v2](../01-tool-use-v2): with a library

---

Agents. [All projects](../../index.md)
