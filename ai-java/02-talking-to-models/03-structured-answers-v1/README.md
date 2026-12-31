# Structured Answers

**An invoice arrives as a friendly mail. The model fills in a form, Java makes a record of it, and then Java does not believe a word.**

![it can only write what fits the form](docs/images/a-form-to-fill-in.svg)

Programs cannot work with chat. They need fields: a seller, a date, a price. Modern models can be forced to fill in a form, a so called schema, and then every answer has the right shape.

But the right shape is not the right content. Here, a small model invents a date and a whole line, in perfect form. A few plain checks in Java notice it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Structured Answers](../../../ai-python/13-ai-engineering/03-structured-answers/README.md), also as [an animation](../../../ai-python/13-ai-engineering/03-structured-answers/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **structured output** | the model may only write what fits the form |
| **schema** | the form: which fields there are, and of which kind |
| **record** | a Java class that only holds data |
| **parsing** | making an object out of a text |
| **validation** | checking whether the content can be true |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Shape of the answer | always right, with a form | mostly right, by asking nicely | a friendly chat, without a form |
| Content | right | right if it is in the text | invented, if something is missing |
| Checking n lines | O(n) | O(n) | O(n) |

The simple rival is a regular expression. For one seller who always writes the same, it is faster, cheaper and never invents. With the tenth seller, it falls apart.

## The code

From [Reader.java](src/main/java/course/structuredanswers/Reader.java):

```java
/** Asks the model, with or without the form, and returns its text as it came. */
String ask(String task, String mail, boolean withForm) throws IOException, InterruptedException {
    ObjectNode body = JSON.valueToTree(Map.of(
            "model", "qwen3:1.7b", "stream", false, "think", false,
            "options", Map.of("temperature", 0, "seed", 1, "num_predict", 300),
            "messages", List.of(Map.of("role", "system", "content", task), Map.of("role", "user", "content", mail))));
    if (withForm) {
        body.set("format", JSON.readTree(FORM));
    }
    var request = HttpRequest.newBuilder(address).timeout(Duration.ofMinutes(2)).POST(BodyPublishers.ofString(JSON.writeValueAsString(body))).build();
    JsonNode answer = JSON.readTree(client.send(request, BodyHandlers.ofString()).body());
    return answer.at("/message/content").asText().strip();
}
```

From [Invoice.java](src/main/java/course/structuredanswers/Invoice.java):

```java
/** Everything that a person should look at. The original text is needed to notice inventions. */
public List<String> problems(String original) {
    var problems = new ArrayList<String>();
    if (date == null) {
        problems.add("the date is missing");
    } else if (!original.contains(String.valueOf(date.getYear()))) {
        problems.add("the year " + date.getYear() + " is not in the text");
    }
    for (Item item : items) {
        if (!original.contains(item.price().toPlainString())) {
            problems.add("the price " + item.price() + " is not in the text");
        }
    }
    BigDecimal sum = items.stream().map(Item::sum).reduce(BigDecimal.ZERO, BigDecimal::add);
    if (sum.compareTo(total) != 0) {
        problems.add("the items make " + sum + ", but the total says " + total);
    }
    return problems;
}
```

| File | What is in it |
| --- | --- |
| [Invoice.java](src/main/java/course/structuredanswers/Invoice.java) | An invoice as the bookkeeping needs it. It knows by itself what is wrong with it. |
| [Mail.java](src/main/java/course/structuredanswers/Mail.java) | Three mails with invoices, as people write them. They are invented. |
| [Reader.java](src/main/java/course/structuredanswers/Reader.java) | Reads an invoice out of a mail. The model has to fill in a form, and cannot write anything else. |
| [Demo.java](src/main/java/course/structuredanswers/Demo.java) | A carpenter's bookkeeping gets invoices by mail, and wants them as Java records. |
| [DemoTest.java](src/test/java/course/structuredanswers/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [InvoiceTest.java](src/test/java/course/structuredanswers/InvoiceTest.java) | The checks that Java does by itself, without any model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trusting an answer because it has the right shape | The form guarantees the fields, not the truth |
| An example value in the instructions | The model copied our example date into the invoice. Describe the form, and do not fill it in |
| Money as double | Zero point one plus zero point two is not exactly zero point three. Use BigDecimal |
| Forcing a field that may be missing | Then the model has to invent something. Allow null |

## When to use it, and when not

- **Yes:** Mails, notes and scans that have to become data
- **No:** Files that already have a structure: read those with an ordinary program

## Try it yourself

1. Which check would notice that three chairs have become four?

   <details><summary>Answer</summary>

   The sum: four times 45.50 plus 210 is not 346.50.

   </details>

2. Which mistake would none of our checks notice?

   <details><summary>Answer</summary>

   A wrong name of the seller, for example. One could check whether it appears in the text.

   </details>

3. Take the example date out of the instructions, and run it with LIVE=1. What changes?

   <details><summary>Answer</summary>

   Try it. Each small change can also change other answers, so look at all three mails.

   </details>

## Sources

- The mails are invented. The model is Qwen3, run by Ollama, whose format option takes a JSON schema. Its answers are quoted as they came.

## The same, written in another way

- [03-structured-answers-v2](../03-structured-answers-v2): with a library

---

Talking to models. [All projects](../../index.md)
