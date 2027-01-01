# Agent Loop

**A parcel is lost, and the lamp is sold out. Nobody has written down what to do in this case. The agent finds its way, makes two mistakes, and learns from both.**

![twenty lines of Java](docs/images/think-act-look.svg)

An agent is a language model in a loop. It thinks, does one step, looks at the result, and thinks again. So it can solve tasks whose steps nobody knew beforehand.

The loop itself is about twenty lines of Java. What matters is everything around it: tools that protect themselves, messages that help, a limit, and a check whether the work is really done.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [The Agent Loop](../../../ai-python/14-agents/02-agent-loop-v1/README.md), also as [an animation](../../../ai-python/14-agents/02-agent-loop-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **agent** | a model that reaches a goal in several steps, with tools |
| **loop** | think, act, look, and again |
| **step limit** | after so many steps, it is over |
| **goal check** | the program looks whether the goal is reached, and does not ask the agent |
| **human in the loop** | a person takes over, or has to agree |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls to the model | one for each step: here about seven | some detours more | the step limit, and then a person takes over |
| What the model reads in k steps | O(k) | O(k squared): everything so far, each time | too much for the model, so keep it short |
| The result | repaired | repaired, with detours | stopped, and nothing is damaged |

The simple rival is an ordinary program with fixed steps: lost, then sold out, then ask. If the same case comes up every day, write that. It is faster, cheaper, and always does the same.

## The code

From [Agent.java](src/main/java/course/agentloop/Agent.java):

```java
public String work(String rules, String task) throws Exception {
    var conversation = new ArrayList<Object>(List.of(Map.of("role", "system", "content", rules), Map.of("role", "user", "content", task)));
    for (int step = 0; step < most; step++) {
        JsonNode message = mind.next(conversation);
        conversation.add(message);
        if (!message.path("tool_calls").isEmpty()) {
            for (JsonNode wish : message.get("tool_calls")) {
                conversation.add(act(wish.at("/function/name").asText(), wish.at("/function/arguments")));
            }
        } else if (reached.getAsBoolean()) {                                // the program checks it, and does not just believe it
            return message.path("content").asText().strip();
        } else {
            log.accept("says: " + message.path("content").asText().strip().replaceAll("\\s+", " "));
            log.accept("  -> not finished yet");
            conversation.add(Map.of("role", "user", "content", "This is not finished: no lamp was sent yet. Go on with the tools."));
        }
    }
    return "stopped after " + most + " steps, a person has to take over";
}
```

```java
private Map<String, Object> act(String name, JsonNode arguments) {
    String input = arguments.isEmpty() ? "" : arguments.elements().next().asText();
    var tool = tools.get(name);
    String result = tool == null ? "error: there is no tool " + name : tool.apply(input);
    log.accept(name + " (" + input + ")");
    log.accept("  -> " + result);
    return Map.of("role", "tool", "tool_name", name, "content", result);
}
```

From [Shop.java](src/main/java/course/agentloop/Shop.java):

```java
/** Checks by itself whether sending is allowed. It does not rely on the agent. */
public String send(String article) {
    if (stock.getOrDefault(article, 0) < 1) {
        return "error: " + article + " is not in stock";
    }
    if (!sent.isEmpty()) {
        return "error: a replacement was already sent";
    }
    if (!article.equals(agreed)) {
        return "error: Ida ordered a red lamp, and has not agreed to a " + article + ". Ask her first";
    }
    stock.merge(article, -1, Integer::sum);
    sent = article;
    return article + " is on its way to Ida, parcel P71";
}
```

| File | What is in it |
| --- | --- |
| [Agent.java](src/main/java/course/agentloop/Agent.java) | The loop: think, act, look at the result, and again. Until the work is really done, or until it has to be stopped. |
| [Model.java](src/main/java/course/agentloop/Model.java) | The language model on this computer. It thinks before each step, and knows which tools there are. |
| [Shop.java](src/main/java/course/agentloop/Shop.java) | A small lamp shop, in which an order has gone wrong. The agent can only look and act through these methods. |
| [Demo.java](src/main/java/course/agentloop/Demo.java) | An order has gone wrong. An agent finds out why, and repairs it step by step. |
| [AgentTest.java](src/test/java/course/agentloop/AgentTest.java) | The loop with a pretended model that follows a script, and the shop with its own rules. |
| [DemoTest.java](src/test/java/course/agentloop/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing the agent when it says that it is done | A small model likes to claim that. Let the program look |
| No limit | One of our attempts asked the customer the same question ten times. Without a limit, it would still be asking |
| Error messages that do not help | Write what is wrong, and what would be right. The agent reads it, like a colleague |
| Rules only in the prompt | Nothing may be sent without consent: this belongs into the method that sends |

## When to use it, and when not

- **Yes:** Tasks whose steps depend on what you find
- **Yes:** When tools can be tried without damage
- **No:** Fixed processes
- **No:** Steps that cannot be undone, without a person who agrees

## Try it yourself

1. What happens if Ida does not want the blue lamp? Which tool is missing then?

   <details><summary>Answer</summary>

   One that gives the money back. Without it, the agent can only go round in circles until the limit.

   </details>

2. Why does the shop check the consent, although the rules already say so?

   <details><summary>Answer</summary>

   Rules for a model are a request. A check in the method is always kept, even if the model is wrong or somebody tricks it.

   </details>

3. How would you find out where the agent loses time?

   <details><summary>Answer</summary>

   Look at the steps in the log. Sending before asking, for example, is a detour that a better description could avoid.

   </details>

## Sources

- The shop and the order are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its steps are quoted as they came, with all detours.

## The same, written in another way

- [02-agent-loop-v2](../02-agent-loop-v2): with a library

---

Agents. [All projects](../../index.md)
