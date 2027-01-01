# Agent Loop with LangChain4j

**The library runs the loop, and we only write the tools. The same task, and the agent takes another way, without ever looking at the order. Is that a problem?**

![a good result can still be luck](docs/images/lucky-or-good.svg)

LangChain4j already contains the loop: whoever gives tools to an assistant gets an agent. So the code becomes short, and the question moves to what the library does not do for you.

That is the check whether the goal was reached, and the rules that nobody may break. Both stay in your own Java code. And they are needed, because an agent does not always take the same way.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [The Agent Loop](../../../ai-python/14-agents/02-agent-loop-v1/README.md), also as [an animation](../../../ai-python/14-agents/02-agent-loop-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **agent** | a model that reaches a goal in several steps, with tools |
| **round trip** | a wish and its result, once there and back |
| **chat memory** | the conversation so far, here with all steps |
| **path** | the steps that an agent takes, and they can differ each time |
| **goal check** | the program looks whether the goal is reached |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls to the model | one for each step: here five | some detours more | the limit, and then a person takes over |
| What the model reads in k steps | O(k) | O(k squared): everything so far, each time | cut off, if the memory is too short |
| Your own code | only the tools | the tools, and a check | the tools, a check, and rules inside of them |

The simple rival is the plain Java form. Its loop has twenty lines, and nothing in it is hidden. Take the library when you already use it for other things.

## The code

From [Agent.java](src/main/java/course/agentloop/Agent.java):

```java
/** Sends the worker back to work if it only claims to be done, but not for ever. */
public String work(String task, int attempts) {
    String next = task;
    for (int i = 0; i < attempts; i++) {
        String said;
        try {
            said = worker.work(next);
        } catch (RuntimeException e) {
            if (!String.valueOf(e.getMessage()).contains("maxToolCallingRoundTrips")) {
                throw e;                                                // something else is broken, and must not be hidden
            }
            return "stopped, too many steps: a person has to take over";
        }
        if (reached.getAsBoolean()) {
            return said == null ? "" : said.strip();
        }
        log.accept("says: " + (said == null ? "nothing" : said.strip().replaceAll("\\s+", " ")));
        log.accept("  -> not finished yet");
        next = "This is not finished: no lamp was sent yet. Go on with the tools.";
    }
    return "stopped after " + attempts + " attempts: a person has to take over";
}
```

From [ShopTools.java](src/main/java/course/agentloop/ShopTools.java):

```java
@Tool("Send an article to the customer")
public String send(Lamp article) {
    return note("send (" + article.name + ")", shop.send(article.name));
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
| [Agent.java](src/main/java/course/agentloop/Agent.java) | LangChain4j runs the loop over the tools. Whether the work is really done is still checked by us. |
| [Shop.java](src/main/java/course/agentloop/Shop.java) | A small lamp shop, in which an order has gone wrong. The agent can only look and act through these methods. |
| [ShopTools.java](src/main/java/course/agentloop/ShopTools.java) | What the agent may do. Every step is written down. |
| [Demo.java](src/main/java/course/agentloop/Demo.java) | The lost parcel again. The library runs the loop, and we only write the tools and the check. |
| [AgentTest.java](src/test/java/course/agentloop/AgentTest.java) | The loop of the library with a pretended model that follows a script. |
| [DemoTest.java](src/test/java/course/agentloop/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing that the library checks the goal | It stops when the model stops asking for tools, no matter whether anything was done |
| Catching every error in the same way | We did that, and a completely different error hid behind, too many steps. Only catch what you expect |
| Expecting the same way each time | A small change, such as the order of the tools, leads to another way. Test the result, and not the way |
| A memory that is too short | Then the agent forgets its first steps, and does them again |

## When to use it, and when not

- **Yes:** Applications that use LangChain4j already
- **Yes:** Tasks whose steps depend on what you find
- **No:** Fixed processes
- **No:** Steps that cannot be undone, without a person who agrees

## Try it yourself

1. The agent never looked at the order. How could you force it to?

   <details><summary>Answer</summary>

   The tool that sends could refuse as long as the order has not been read. A rule in the tool is always kept.

   </details>

2. Why do the tests use a pretended model with a script?

   <details><summary>Answer</summary>

   So each way can be tested on purpose, even the silly ones, and always with the same result.

   </details>

3. Where would you write down the steps in a real system?

   <details><summary>Answer</summary>

   In the log, with a mark for each task, so that all steps of one task can be found again.

   </details>

## Sources

- LangChain4j, docs.langchain4j.dev. The shop and the order are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its steps are quoted as they came.

## The same, written in another way

- [02-agent-loop-v1](../02-agent-loop-v1): plain Java

---

Agents. [All projects](../../index.md)
