# Agent Memory

**Mara tells the waiter that she is allergic to nuts. Tomorrow, he should still know it. But what may he write down, what must never get lost, and how does she get out of his notebook again?**

![only what matters, and only what was said](docs/images/what-is-worth-a-note.svg)

A language model forgets everything after each call. An assistant that knows its guests needs a notebook, and your program has to keep it.

The waiter in this project picks the facts out of what a guest says, writes them into a file, and reads them before each answer. An allergy is treated with special care: it is never overwritten, and Java itself takes the dangerous cakes off the card.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Agent Memory](../../../ai-python/14-agents/03-agent-memory-v1/README.md), also as [an animation](../../../ai-python/14-agents/03-agent-memory-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **long-term memory** | what is still known tomorrow, kept in a file or a database |
| **short-term memory** | the conversation so far |
| **fact** | a short note with a kind and a value |
| **to extract** | to pick the facts out of a text |
| **the right to be forgotten** | people may have their data deleted |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Finding the notes of one guest | O(1) to O(log n) | O(log n) | O(log n), by the name of the guest |
| What the model reads with n facts | a few words | O(n) | too much, so only keep what is needed |
| Calls to the model for each message | one to answer | two: listen and answer | two, and the listening one thinks for a while |

The simple rival is a form: name, allergies, drink. If you really need an allergy for certain, ask for it with a form. Nobody has to guess then.

## The code

From [Waiter.java](src/main/java/course/agentmemory/Waiter.java):

```java
/** Writes down what is new, but only what the guest has really said. */
public boolean listen(String guest, String message) throws IOException {
    boolean news = false;
    for (Fact fact : listener.listen(message).facts()) {
        if (!said(message, fact.value())) {
            continue;
        }
        news = true;
        switch (fact.kind()) {
            case NAME -> notebook.note(guest, "name", fact.value());
            case FAVOURITE_DRINK -> notebook.note(guest, "favourite drink", fact.value());
            case ALLERGY -> notebook.add(guest, "allergy", fact.value());     // never replaced: a lost allergy would be dangerous
        }
    }
    return news;
}
```

```java
/** The model only sees the cakes that this guest may eat. So it cannot recommend a wrong one by mistake. */
public String answer(String guest, String message) {
    var known = new TreeMap<>(notebook.about(guest));
    List<String> allergies = known.containsKey("allergy") ? List.of(known.get("allergy").split(", ")) : List.of();
    String notes = known.isEmpty() ? "none" : known.entrySet().stream().map(e -> e.getKey() + ": " + e.getValue()).collect(Collectors.joining(", "));
    return speaker.answer(String.join(", ", Card.safeFor(allergies)), notes, message).strip();
}
```

From [Notebook.java](src/main/java/course/agentmemory/Notebook.java):

```java
/** For facts that must never get lost: a new one joins the old ones. */
public void add(String guest, String kind, String value) throws IOException {
    String old = about(guest).getOrDefault(kind, "");
    if (!List.of(old.split(", ")).contains(value)) {
        note(guest, kind, old.isEmpty() ? value : old + ", " + value);
    }
}
```

From [Card.java](src/main/java/course/agentmemory/Card.java):

```java
/** Everything without the things that the guest must not have. Java decides this, and not the model. */
public static List<String> safeFor(List<String> allergies) {
    return ITEMS.stream().filter(item -> allergies.stream().noneMatch(a -> touches(item, a))).map(Item::name).toList();
}
```

| File | What is in it |
| --- | --- |
| [Card.java](src/main/java/course/agentmemory/Card.java) | What the café has, and what is in it. |
| [Notebook.java](src/main/java/course/agentmemory/Notebook.java) | What is known about each guest, in a file. It is still there when the program starts again tomorrow. |
| [Waiter.java](src/main/java/course/agentmemory/Waiter.java) | The waiter of a small café. It writes down what matters, and reads it before each answer. |
| [Demo.java](src/main/java/course/agentmemory/Demo.java) | A small café, where the waiter still knows you tomorrow. |
| [DemoTest.java](src/test/java/course/agentmemory/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [WaiterTest.java](src/test/java/course/agentmemory/WaiterTest.java) | The notes of the waiter, with a pretended model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving an allergy to the model | It called an apple cake safe, although an allergy to apples was in its notes. Let Java take it off the card |
| Overwriting everything with the newest | For a favourite drink, that is right. For an allergy, it is dangerous |
| Writing down what was never said | Check that the word is really in the message |
| Keeping everything for ever | Collect only what you need, show it to people, and delete it if they ask for it |

## When to use it, and when not

- **Yes:** Assistants that see the same people again
- **Yes:** Preferences that change now and then
- **No:** Facts that must be certain: take a form
- **No:** Anything that people would not want to have written down

## Try it yourself

1. What happens if Mara says that she is no longer allergic to nuts?

   <details><summary>Answer</summary>

   Nothing is removed, since an allergy is only ever added. For that, a person should ask again, and then delete it on purpose.

   </details>

2. Why is the whole file first written under another name?

   <details><summary>Answer</summary>

   If the power fails while writing, the old notes are still complete. Half a file would be worse than an old one.

   </details>

3. Table 4 is not a person. What would be better in a real café?

   <details><summary>Answer</summary>

   A login or a guest card. Otherwise the next guest at the table gets Mara's notes.

   </details>

## Sources

- The café and its guests are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its answers are quoted as they came.

---

Agents. [All projects](../../index.md)
