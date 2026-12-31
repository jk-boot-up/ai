# Chat and Streaming

**A travel desk answers word by word, so nobody has to wait. And it remembers who is asking, without reading the whole conversation each time.**

![the reader starts, while the model is still writing](docs/images/word-by-word.svg)

Two things make a chat pleasant. The answer appears while it is being written, and the other side remembers what you said at the beginning.

The first is called streaming, and is easy with a library. The second is a question of space: everything that is remembered has to be read again with each question. This project keeps the last messages, and makes a short note of all the older ones.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Context Engineering](../../../ai-python/13-ai-engineering/10-context-engineering/README.md), also as [an animation](../../../ai-python/13-ai-engineering/10-context-engineering/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **streaming** | the answer arrives in pieces, while it is being written |
| **callback** | a method of yours that is called when something happens |
| **context window** | how much a model can read at once |
| **sliding window** | only the last messages are kept |
| **summary memory** | older messages are replaced by a short note |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Until the first word appears | one piece, a moment | one piece, after reading everything | without streaming: the whole answer |
| Read in a conversation of k questions | O(k), with a window or a note | O(k) | O(k squared), when everything is sent along |
| What is remembered | everything | the last messages, and the note | only the last messages |

The simple rival is a window: keep the last messages, and forget the rest. It is free, and enough if every question stands on its own.

## The code

From [Desk.java](src/main/java/course/chatandstreaming/Desk.java):

```java
/** Hands over every piece as soon as it arrives. The result is there when the answer is complete. */
public ChatResponse ask(String question, Consumer<String> show) {
    memory.add(UserMessage.from(question));
    var done = new CompletableFuture<ChatResponse>();
    model.chat(ChatRequest.builder().messages(memory.messages()).build(), new StreamingChatResponseHandler() {
        @Override
        public void onPartialResponse(String piece) {
            show.accept(piece);
        }

        @Override
        public void onCompleteResponse(ChatResponse response) {
            done.complete(response);
        }

        @Override
        public void onError(Throwable error) {
            done.completeExceptionally(error);
        }
    });
    ChatResponse response = done.join();
    memory.add(AiMessage.from(response.aiMessage().text()));
    return response;
}
```

From [ShortMemory.java](src/main/java/course/chatandstreaming/ShortMemory.java):

```java
public void add(ChatMessage message) {
    recent.add(message);
    if (recent.size() > keep + 1) {                                   // always a question together with its answer
        var old = new ArrayList<>(recent.subList(0, 2));
        recent.subList(0, 2).clear();
        String said = old.getFirst() instanceof UserMessage user ? user.singleText() : "";      // only the customer's own words
        note = summarise.apply((note.isEmpty() ? "" : "Known so far: " + note + "\n") + "The customer says: " + said);
    }
}
```

| File | What is in it |
| --- | --- |
| [Desk.java](src/main/java/course/chatandstreaming/Desk.java) | A travel desk that answers word by word, and keeps the conversation in its memory. |
| [ShortMemory.java](src/main/java/course/chatandstreaming/ShortMemory.java) | Keeps the last messages word for word, and everything older only as a short note. |
| [Demo.java](src/main/java/course/chatandstreaming/Demo.java) | A travel desk that shows its answers word by word, and does not forget what was said at the beginning. |
| [DemoTest.java](src/test/java/course/chatandstreaming/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [DeskTest.java](src/test/java/course/chatandstreaming/DeskTest.java) | The memory and the desk, with a pretended model that speaks in pieces. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing that streaming is faster | The whole answer takes just as long. Only the waiting feels shorter |
| Forgetting the error in the middle | A stream can break off after half a sentence. Handle that, and tell the user |
| Putting everything into the note | Ours became muddled when the answers of the desk were in it. Now it only contains what the customer said |
| Throwing away the rules with the old messages | They always stay in front |

## When to use it, and when not

- **Yes:** Everything where a person reads along
- **Yes:** Long conversations
- **No:** Programs that need the complete answer: there, streaming only makes things harder

## Try it yourself

1. The note is written by the model as well. What does that cost, and when would you do it?

   <details><summary>Answer</summary>

   One more call for each old message. You could do it after the answer, while the customer is reading.

   </details>

2. Which facts about a customer would you not leave to a note?

   <details><summary>Answer</summary>

   Important ones, such as an allergy or a booking number. Those belong in a field of your database.

   </details>

3. Why does the memory always remove two messages at once?

   <details><summary>Answer</summary>

   A question and its answer belong together. Half of a pair would confuse the model.

   </details>

## Sources

- The conversation is invented. The model is Qwen3, run by Ollama. Its answers and the counted word pieces are quoted as they came.

---

Talking to models. [All projects](../../index.md)
