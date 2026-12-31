# Calling a Model with Spring AI

**The same bookshop for a team that works with Spring: a question reads like a sentence, and the memory is plugged in.**

![request, question, go, text](docs/images/a-question-like-a-sentence.svg)

Many Java teams already work with Spring. For them there is Spring AI. It does the same as LangChain4j, but in the style of Spring: a client that is used like a sentence, and small helpers that are plugged into each call.

This project uses it without Spring Boot, so that you see all the parts. In a real application, a few lines of configuration would put them together.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Calling a Model](../../../ai-python/13-ai-engineering/01-calling-a-model/README.md), also as [an animation](../../../ai-python/13-ai-engineering/01-calling-a-model/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 140 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **chat client** | the object through which a Spring program talks to a model |
| **fluent style** | calls that are joined together and read like a sentence |
| **advisor** | a helper that is plugged in, and works before and after each call |
| **session** | one conversation, with everything that was said in it |
| **default** | what holds for every question, unless you say something else |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer | as fast as the model | as fast as the model | until the timeout |
| Space for n conversations | O(n) | grows with their length | no limit, unless you set one |
| Fit | a Spring application | any larger service | a small tool: many parts for one call |

The simple rival is LangChain4j without a framework. Both can do almost the same. Take the one that fits what your team already knows.

## The code

From [Shop.java](src/main/java/course/callingamodel/Shop.java):

```java
public static OllamaChatModel model(String address, String name) {
    return OllamaChatModel.builder()
            .ollamaApi(OllamaApi.builder().baseUrl(address).build())
            .options(OllamaChatOptions.builder().model(name).temperature(0.0).seed(1).disableThinking().build())
            .build();
}
```

```java
/** A client that always sends the rules, and remembers each conversation. */
public static ChatClient clerk(OllamaChatModel model) {
    var sessions = DefaultSessionService.builder().sessionRepository(InMemorySessionRepository.builder().build()).build();
    return ChatClient.builder(model)
            .defaultSystem("You are the helper of a small bookshop. Answer in one short sentence.")
            .defaultAdvisors(SessionAdvisors.builder(sessions).build())
            .build();
}
```

| File | What is in it |
| --- | --- |
| [Shop.java](src/main/java/course/callingamodel/Shop.java) | The parts that Spring Boot would normally put together from a few lines of configuration. |
| [Demo.java](src/main/java/course/callingamodel/Demo.java) | The bookshop once more, for a team that already works with Spring. |
| [DemoTest.java](src/test/java/course/callingamodel/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [ShopTest.java](src/test/java/course/callingamodel/ShopTest.java) | The shop with Spring AI, with the recorded answers of the real model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Following an old example for the memory | The older memory classes are on their way out. Sessions have taken their place |
| Forgetting to say which conversation it is | Spring AI refuses the call, and that is good: nobody reads the words of somebody else |
| Choosing Spring only for one call to a model | Then the framework is larger than the task |

## When to use it, and when not

- **Yes:** Applications that already use Spring
- **No:** Small tools and libraries
- **No:** Teams without Spring: LangChain4j needs less around it

## Try it yourself

1. The pirate has a session of its own. What could happen in the session of a normal customer?

   <details><summary>Answer</summary>

   The earlier messages would still be there, in a normal tone. The model might fall back into it.

   </details>

2. What is a good place for a helper that counts word pieces?

   <details><summary>Answer</summary>

   An advisor: it sees every call, and no other code has to change.

   </details>

3. Why does the call without a session fail, instead of simply starting a new one?

   <details><summary>Answer</summary>

   A forgotten session is almost always a mistake, and a dangerous one. An error is noticed at once.

   </details>

## Sources

- Spring AI, docs.spring.io/spring-ai. The model is Qwen3, run by Ollama. Its answers are quoted as they came.

## The same, written in another way

- [01-calling-a-model-v1](../01-calling-a-model-v1): plain Java
- [01-calling-a-model-v2](../01-calling-a-model-v2): with a library

---

Talking to models. [All projects](../../index.md)
