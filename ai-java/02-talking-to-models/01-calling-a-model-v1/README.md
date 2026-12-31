# Calling a Model from Java

**A language model is only a program at an address. A small bookshop asks it a question with nothing but the HTTP client of Java.**

![three things, and nothing more](docs/images/what-travels-over-the-wire.svg)

For a Java program, a language model is one more service. You send a piece of text to an address, and get a piece of text back. Everything else is habit.

Here, this is done without any AI library, so that you see what really travels over the wire. The model runs on your own computer, for free. Its real answers are recorded, so the project also works without it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Calling a Model](../../../ai-python/13-ai-engineering/01-calling-a-model/README.md), also as [an animation](../../../ai-python/13-ai-engineering/01-calling-a-model/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **prompt** | the text that is sent to the model |
| **system message** | the rules, which come before the conversation |
| **token, or word piece** | a word or a part of one; models read, write and charge in these |
| **temperature** | how daring the choice of words is; zero always takes the most likely one |
| **stateless** | the model remembers nothing between two calls |
| **timeout** | how long you are willing to wait |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer | a short answer: under a second | some seconds | until the timeout, here two minutes |
| What the k-th question of a conversation costs | O(1), if nothing is sent along | O(k): everything so far is sent again | too long for the model |
| Quality | the rules and facts are in the prompt | polite and roughly right | invented, and just as polite |

The simple rival is a page with frequent questions. It is free, fast and never invents anything, but it only answers what somebody has thought of.

## The code

From [Model.java](src/main/java/course/callingamodel/Model.java):

```java
/** What is sent: the name of the model, the whole conversation, and a few settings. */
String question(List<Message> conversation) throws IOException {
    return JSON.writeValueAsString(Map.of(
            "model", name,
            "messages", conversation,
            "stream", false,                                     // the whole answer at once
            "think", false,                                      // no long thinking aloud first
            "options", Map.of("temperature", 0, "seed", 1)));    // the same question, the same answer
}
```

```java
/** Sends the whole conversation, and waits for the next message. */
public Answer ask(List<Message> conversation) throws IOException, InterruptedException {
    var request = HttpRequest.newBuilder(address)
            .timeout(Duration.ofMinutes(2))                      // a model may think for a while, but not for ever
            .header("Content-Type", "application/json")
            .POST(BodyPublishers.ofString(question(conversation)))
            .build();
    var response = client.send(request, BodyHandlers.ofString());
    JsonNode body = JSON.readTree(response.body());
    if (response.statusCode() != 200) {
        throw new IOException("the model says " + response.statusCode() + ": " + body.path("error").asText());
    }
    return new Answer(body.at("/message/content").asText().strip(), body.path("prompt_eval_count").asInt(), body.path("eval_count").asInt());
}
```

| File | What is in it |
| --- | --- |
| [Model.java](src/main/java/course/callingamodel/Model.java) | A language model at some address, asked with nothing but the HTTP client of Java. |
| [Demo.java](src/main/java/course/callingamodel/Demo.java) | The website of a small bookshop asks a language model for the first time. |
| [DemoTest.java](src/test/java/course/callingamodel/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [ModelTest.java](src/test/java/course/callingamodel/ModelTest.java) | The way over the wire, tested with a pretended model that always gives the same answer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Putting the JSON together with plus signs | The first quotation mark in a question breaks it. Use a JSON library |
| No timeout | One day the model hangs, and your threads with it |
| Expecting it to remember | Send the conversation along each time |
| Believing what sounds friendly | Without your facts, it invents some. Later projects deal with that |

## When to use it, and when not

- **Yes:** To understand what every AI library does
- **Yes:** One small call, when a library is too much
- **No:** Larger applications: memory, tools and other models come for free with a library

## Try it yourself

1. Change the rules so that the clerk also says how sure it is. What do you have to do, besides changing the text?

   <details><summary>Answer</summary>

   Run it with LIVE=1. A new text is a new question, and it is not recorded yet.

   </details>

2. Why does the last question of a long conversation cost more than the first one?

   <details><summary>Answer</summary>

   Everything before it is sent and read again.

   </details>

3. Which line of the class would you change to wait only ten seconds?

   <details><summary>Answer</summary>

   The one with timeout. The exception is an HttpTimeoutException.

   </details>

## Sources

- The model is Qwen3, a small open model, run by Ollama on a computer with 8 GB. Its answers are quoted as they came.

## The same, written in another way

- [01-calling-a-model-v2](../01-calling-a-model-v2): with a library
- [01-calling-a-model-v3](../01-calling-a-model-v3): with Spring AI

---

Talking to models. [All projects](../../index.md)
