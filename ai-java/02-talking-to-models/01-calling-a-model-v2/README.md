# Calling a Model with LangChain4j

**You write a Java interface with one method. The library writes the rest: messages, memory, errors, and the change to another model.**

![the shop only knows the interface](docs/images/an-interface-without-a-class.svg)

Calling a model by hand takes one class, and it grows with every wish: memory, several customers, other models, retries. LangChain4j is the best-known Java library that brings all of this along.

Its nicest idea is this: the model hides behind an ordinary Java interface. The rest of your program does not notice that an AI is behind it, and your tests do not need one.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Calling a Model](../../../ai-python/13-ai-engineering/01-calling-a-model/README.md), also as [an animation](../../../ai-python/13-ai-engineering/01-calling-a-model/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **AI service** | a Java interface that LangChain4j fills with life |
| **chat memory** | keeps the last messages, and sends them along |
| **memory id** | says whose conversation it is |
| **chat model** | the part that knows the address and the name of the model |
| **test double** | a simple stand-in for something expensive |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer | as fast as the model | as fast as the model | until the timeout |
| Space for n customers with ten messages each | O(n) | O(n) | O(n): old customers have to be cleared away at some point |
| Lines of your own code | one, for a single question | about thirty | more than by hand, for things that the library does not foresee |

The simple rival is the class that we wrote by hand. For a single call, it is enough, and has no dependencies.

## The code

From [Shop.java](src/main/java/course/callingamodel/Shop.java):

```java
/** The only place that knows which model is used. For a paid service, only this method would change. */
public static ChatModel model(String address, String name) {
    return OllamaChatModel.builder()
            .baseUrl(address)
            .modelName(name)
            .temperature(0.0)
            .seed(1)
            .think(false)
            .timeout(Duration.ofMinutes(2))
            .maxRetries(1)
            .build();
}
```

```java
/** A clerk who remembers the last ten messages of each customer, and never mixes them up. */
public static Clerk clerk(ChatModel model) {
    return AiServices.builder(Clerk.class)
            .chatModel(model)
            .chatMemoryProvider(customer -> MessageWindowChatMemory.withMaxMessages(10))
            .build();
}
```

From [Clerk.java](src/main/java/course/callingamodel/Clerk.java):

```java
/** The helper of the bookshop, as the rest of the program sees it. Nobody writes the class for it: LangChain4j does. */
public interface Clerk {

    @SystemMessage("You are the helper of a small bookshop. Answer in one short sentence.")
    String answer(@MemoryId String customer, @UserMessage String question);
}
```

| File | What is in it |
| --- | --- |
| [Clerk.java](src/main/java/course/callingamodel/Clerk.java) | The helper of the bookshop, as the rest of the program sees it. Nobody writes the class for it: LangChain4j does. |
| [Shop.java](src/main/java/course/callingamodel/Shop.java) | Puts the parts together: which model, and how much of a conversation it gets to see. |
| [Demo.java](src/main/java/course/callingamodel/Demo.java) | The bookshop again. This time, a library writes the messages, remembers the conversation, and reads the answer. |
| [DemoTest.java](src/test/java/course/callingamodel/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [ShopTest.java](src/test/java/course/callingamodel/ShopTest.java) | The shop, tested with a pretended model that notes what it was sent. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| One memory for everybody | Then Ben reads what Olga said. Give every conversation its own id |
| A memory without a limit | Each question becomes slower and more expensive. Ten or twenty messages are often enough |
| Using the class of a particular model everywhere | Only one method should know it. The rest works with ChatModel or your own interface |

## When to use it, and when not

- **Yes:** Java applications of any kind that talk to models
- **Yes:** When you want to stay free to change the model
- **No:** A single call in a small tool
- **No:** Teams that are at home in Spring: there, Spring AI may fit better

## Try it yourself

1. Add a second method to the interface that translates a sentence into French. How much code does it need?

   <details><summary>Answer</summary>

   Two lines: the method, and its own system message above it.

   </details>

2. The memory keeps ten messages. After how many questions has it forgotten Olga's name?

   <details><summary>Answer</summary>

   The rules do not count. Each question with its answer takes two places, so the fifth question after her introduction brings the eleventh message, and her name is gone.

   </details>

3. Which method do you change to use a paid model?

   <details><summary>Answer</summary>

   Only Shop.model. It returns a ChatModel, and nobody else knows which one.

   </details>

## Sources

- LangChain4j, docs.langchain4j.dev. The model is Qwen3, run by Ollama. Its answers are quoted as they came.

## The same, written in another way

- [01-calling-a-model-v1](../01-calling-a-model-v1): plain Java
- [01-calling-a-model-v3](../01-calling-a-model-v3): with Spring AI

---

Talking to models. [All projects](../../index.md)
