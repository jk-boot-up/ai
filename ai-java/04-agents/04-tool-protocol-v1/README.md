# Tool Protocol

**A town library wants every assistant to be able to search its catalogue. But each assistant is built differently. So they agree on a language: one message per line, and three questions are enough.**

![a short greeting, and both know where they stand](docs/images/two-programs-say-hello.svg)

The Model Context Protocol, MCP for short, is an agreement on how assistants and tools talk to each other. Whoever offers a tool writes one server, and every assistant that knows the protocol can use it.

This project builds both sides in plain Java, without any library: a server with the catalogue, and a client that starts it and asks. No language model is needed for that, and so you see every message.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Tool Protocol](../../../ai-python/14-agents/05-tool-protocol-v1/README.md), also as [an animation](../../../ai-python/14-agents/05-tool-protocol-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 70 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **protocol** | an agreement on who says what, and how |
| **MCP** | the Model Context Protocol, for tools and assistants |
| **server** | offers the tools, here the library |
| **client** | the side of the assistant, which asks |
| **JSON-RPC** | questions and answers in JSON, and each has a number |
| **notification** | a message that expects no answer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Connections for a assistants and t tools | O(a + t) with a protocol | O(a + t) | O(a times t), if each pair has its own way |
| One call | well under a millisecond, when it is running | as long as the tool needs | the tool hangs, so set a time limit |
| Starting the server | once at the beginning | a fraction of a second | a new program for each question, please do not |

The simple rival is a Java method, as in the projects before. If the tool and the assistant are in the same program, you need no protocol. It pays off when others want to use your tool.

## The code

From [Server.java](src/main/java/course/toolprotocol/Server.java):

```java
/** One message in, one message out. A notification gets no answer. */
static String answer(String line) throws IOException {
    JsonNode message;
    try {
        message = JSON.readTree(line);
    } catch (IOException e) {
        return error(null, -32700, "this is not JSON");
    }
    JsonNode id = message.get("id");
    if (id == null) {
        return null;
    }
    return switch (message.path("method").asText()) {
        case "initialize" -> result(id, Map.of("protocolVersion", PROTOCOL, "capabilities", Map.of("tools", Map.of()), "serverInfo", Map.of("name", "town library", "version", "1")));
        case "ping" -> result(id, Map.of());
        case "tools/list" -> result(id, Map.of("tools", List.of(Map.of("name", "find_book", "description", "Finds books by a word in the title or by the author, and says whether they are on the shelf",
                "inputSchema", Map.of("type", "object", "properties", Map.of("word", Map.of("type", "string")), "required", List.of("word"))))));
        case "tools/call" -> call(id, message.path("params"));
        default -> error(id, -32601, "unknown method " + message.path("method").asText());
    };
}
```

From [Client.java](src/main/java/course/toolprotocol/Client.java):

```java
/** Which tools the server has. */
public List<String> tools() throws IOException {
    return ask("tools/list", Map.of()).get("tools").valueStream().map(t -> t.get("name").asText() + ": " + t.get("description").asText()).toList();
}
```

```java
public String call(String tool, Map<String, Object> arguments) throws IOException {
    return ask("tools/call", Map.of("name", tool, "arguments", arguments)).at("/content/0/text").asText();
}
```

| File | What is in it |
| --- | --- |
| [Catalogue.java](src/main/java/course/toolprotocol/Catalogue.java) | The catalogue of a town library. |
| [Client.java](src/main/java/course/toolprotocol/Client.java) | Starts a server as a program of its own, and talks to it. It knows nothing about libraries, only the protocol. |
| [Server.java](src/main/java/course/toolprotocol/Server.java) | Opens the catalogue to every assistant that speaks the Model Context Protocol. It reads one message per line, and answers with one line. |
| [Demo.java](src/main/java/course/toolprotocol/Demo.java) | The town library opens its catalogue to every assistant, whoever has built it. |
| [DemoTest.java](src/test/java/course/toolprotocol/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [ServerTest.java](src/test/java/course/toolprotocol/ServerTest.java) | The messages of the protocol, and a real conversation with the other program. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Printing something else to the normal output | One friendly greeting there, and the client cannot read the line. Messages for people go to the error output |
| Answering a notification | It has no number, so nobody is waiting for an answer |
| Treating each mistake in the same way | An unknown tool is an error of the protocol. A missing word is a result that the model can read, and correct |
| Starting any server from the internet | It runs as a program on your computer, with all your rights. Only take those that you trust |

## When to use it, and when not

- **Yes:** Tools for several assistants
- **Yes:** Tools that other people or teams offer
- **No:** A tool that only your own program uses
- **No:** Servers from unknown people

## Try it yourself

1. Add a tool that says how many books there are. What has to be changed on the client?

   <details><summary>Answer</summary>

   Nothing! It asks for the list, and the new tool is in it. That is the point of the protocol.

   </details>

2. Why does each question have a number?

   <details><summary>Answer</summary>

   So that the answer can be matched. A server may be working on several questions, and answer a short one first.

   </details>

3. Let the server print a greeting when it starts. What happens?

   <details><summary>Answer</summary>

   The client tries to read it as JSON, and fails. In this protocol, the normal output belongs to the messages alone.

   </details>

## Sources

- The Model Context Protocol, modelcontextprotocol.io. This project shows a small part of it. The books are invented.

## The same, written in another way

- [04-tool-protocol-v2](../04-tool-protocol-v2): with a library

---

Agents. [All projects](../../index.md)
