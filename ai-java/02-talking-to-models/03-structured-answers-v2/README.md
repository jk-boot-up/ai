# Structured Answers with LangChain4j

**The return type of a Java method becomes the form that the model fills in. The form is easy now, and thinking about it is still your job.**

![the return type becomes the form](docs/images/the-return-type-is-the-form.svg)

With LangChain4j, you write a Java record and use it as the return type of a method. The library makes the form out of it, sends it along, and fills your record with the answer.

What it cannot do for you: decide which fields are required, what the model should do and what Java should do, and whether the answer is true.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Structured Answers](../../../ai-python/13-ai-engineering/03-structured-answers/README.md), also as [an animation](../../../ai-python/13-ai-engineering/03-structured-answers/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **return type** | what a Java method gives back; here, it is also the form for the model |
| **annotation** | a note above a field or method that a library can read |
| **required** | this field must not be left out |
| **enum** | a fixed list of possible values |
| **classification** | putting something into one of a few groups |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Your own code for one form | a record | a record, with descriptions | a second record, if the real one is too demanding |
| Shape of the answer | always right | always right | an exception, if the answer was cut off |
| Content | right | right if it only has to be copied | invented, or one of the wrong values |

The simple rival is the form written by hand, from the other project. It is more text, but nothing about it is hidden.

## The code

From [InvoiceForm.java](src/main/java/course/structuredanswers/InvoiceForm.java):

```java
/** What the model has to fill in. It is simpler than the real invoice, and every field that must not be missing says so. */
public record InvoiceForm(
        @JsonProperty(required = true) @Description("the shop that sends the invoice") String seller,
        @JsonProperty(required = true) @Description("the date exactly as it is written in the mail, or the word none") String date,
        @JsonProperty(required = true) List<Line> items,
        @JsonProperty(required = true) @Description("what has to be paid in the end") BigDecimal total) {

    /** One line of the form. */
    public record Line(
            @JsonProperty(required = true) String name,
            @JsonProperty(required = true) int count,
            @JsonProperty(required = true) @Description("the price of one piece") BigDecimal price) {
    }

    private static final DateTimeFormatter WRITTEN = DateTimeFormatter.ofPattern("d MMMM yyyy", Locale.ENGLISH);

    /** The real invoice. The model only copies the date, and Java understands it. A date that cannot be read is no date. */
    public Invoice toInvoice() {
        LocalDate day;
        try {
            day = LocalDate.parse(date, WRITTEN);
        } catch (DateTimeParseException e) {
            day = null;
        }
        return new Invoice(seller, day, items.stream().map(i -> new Invoice.Item(i.name(), i.count(), i.price())).toList(), total);
    }
}
```

From [Bookkeeper.java](src/main/java/course/structuredanswers/Bookkeeper.java):

```java
/** Returns records instead of text. LangChain4j makes a form out of the record, and the record out of the answer. */
public interface Bookkeeper {

    @SystemMessage("Read the invoice out of the mail.")
    InvoiceForm read(String mail);

    @SystemMessage("""
            What is the mood of this mail?
            ANGRY: the writer complains or has lost patience.
            NEUTRAL: a plain request or a fact.
            FRIENDLY: the writer thanks or praises.""")
    Mood mood(String mail);

    /** One of a few fixed answers. */
    enum Mood {
        FRIENDLY, NEUTRAL, ANGRY
    }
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
| [Bookkeeper.java](src/main/java/course/structuredanswers/Bookkeeper.java) | Returns records instead of text. LangChain4j makes a form out of the record, and the record out of the answer. |
| [Invoice.java](src/main/java/course/structuredanswers/Invoice.java) | An invoice as the bookkeeping needs it. It knows by itself what is wrong with it. |
| [InvoiceForm.java](src/main/java/course/structuredanswers/InvoiceForm.java) | What the model has to fill in. It is simpler than the real invoice, and every field that must not be missing says so. |
| [Mail.java](src/main/java/course/structuredanswers/Mail.java) | Three mails with invoices, as people write them. They are invented. |
| [Demo.java](src/main/java/course/structuredanswers/Demo.java) | The bookkeeping again. This time, the form comes from the Java record itself. |
| [DemoTest.java](src/test/java/course/structuredanswers/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [InvoiceFormTest.java](src/test/java/course/structuredanswers/InvoiceFormTest.java) | From the form that the model fills in to the real invoice. |
| [InvoiceTest.java](src/test/java/course/structuredanswers/InvoiceTest.java) | The checks that Java does by itself, without any model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting to mark fields as required | Then a small model likes to leave some out |
| Giving the model the real class of your program | Give it a simpler form, and let Java make the real object |
| Asking the model to convert a date | Let it copy the date as it is written. Java converts it without mistakes |
| An enum without explanations | ANGRY and NEUTRAL are only words. Say when each one is meant |

## When to use it, and when not

- **Yes:** Whenever an answer has to go on into your program
- **No:** When the answer is a text for people: then leave it as a text

## Try it yourself

1. Add the currency to the form. What do you write above it, so that nothing is invented?

   <details><summary>Answer</summary>

   That it has to be written in the mail, or the word none. And a check whether it is in the text.

   </details>

2. Why does the form have a text for the date, and the invoice a real date?

   <details><summary>Answer</summary>

   The model is good at copying and bad at converting. The form fits the model, and the invoice fits your program.

   </details>

3. The neutral mail was called angry. How would you go on?

   <details><summary>Answer</summary>

   As with prompts: collect a dozen mails with known moods, add examples, and count.

   </details>

## Sources

- LangChain4j, docs.langchain4j.dev. The mails are invented. The model is Qwen3, run by Ollama. Its answers are quoted as they came.

## The same, written in another way

- [03-structured-answers-v1](../03-structured-answers-v1): plain Java

---

Talking to models. [All projects](../../index.md)
