# Answers from Documents with LangChain4j

**One more line, and the assistant looks up the handbook by itself. But half of its answers are wrong, until we change the order of two paragraphs.**

![two lines, and two more right answers](docs/images/the-order-makes-the-difference.svg)

With LangChain4j, looking up and answering is one more line in the assistant. The library searches, puts the pages into the message, and hands over the sources with the answer.

Convenient things have defaults, and somebody has chosen them. Here, one of them does not suit our small model at all. The project shows how to notice this, and how to change it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Answers from Documents](../../../ai-python/13-ai-engineering/07-answers-from-documents-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/07-answers-from-documents-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **content retriever** | the part that looks up the pieces that fit |
| **retrieval augmentor** | puts together looking up, sorting, and building the message |
| **content injector** | decides how pages and question stand in the message |
| **default** | what a library does if you say nothing |
| **source** | the piece on which an answer is based |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One question to n pages | O(n), and no call, if no page fits | O(n), and one call | O(n), and one call |
| Right, of six | 5, with our own order | 3, with the default | 0, without the handbook |
| Your own code | one line, with all defaults | a template and a check | each part exchanged for your own |

The simple rival is the plain Java form. It has about a hundred lines, got all six questions right, and nothing in it is hidden.

## The code

From [Library.java](src/main/java/course/answersfromdocuments/Library.java):

```java
/** Looks up the two nearest pages, if they are near enough. */
static ContentRetriever search(EmbeddingModel map, List<Page> pages) {
    var store = new InMemoryEmbeddingStore<TextSegment>();
    var texts = pages.stream().map(p -> TextSegment.from("Page %d, %s: %s".formatted(p.number(), p.title(), p.text()), Metadata.from(Map.of("page", p.number())))).toList();
    store.addAll(map.embedAll(texts).content(), texts);
    return EmbeddingStoreContentRetriever.builder().embeddingStore(store).embeddingModel(map).maxResults(2).minScore(0.6).build();
}
```

```java
/** The same, but with our own order: the pages come first, and the question at the end. */
static Assistant careful(ChatModel model, ContentRetriever search) {
    var order = DefaultContentInjector.builder().promptTemplate(PromptTemplate.from("Pages of the handbook:\n{{contents}}\n\nQuestion: {{userMessage}}")).build();
    var lookUp = DefaultRetrievalAugmentor.builder().contentRetriever(search).contentInjector(order).build();
    return AiServices.builder(Assistant.class).chatModel(model).retrievalAugmentor(lookUp).build();
}
```

```java
/** Asks only if a page was found. Without one, the library would simply pass the question on. */
static String answer(Assistant assistant, ContentRetriever search, String question) {
    return search.retrieve(Query.from(question)).isEmpty() ? NOTHING : assistant.ask(question).content().strip();
}
```

| File | What is in it |
| --- | --- |
| [Assistant.java](src/main/java/course/answersfromdocuments/Assistant.java) | The assistant for the staff. The result also carries the pages that were read. |
| [Handbook.java](src/main/java/course/answersfromdocuments/Handbook.java) | The staff handbook of an invented company. |
| [Library.java](src/main/java/course/answersfromdocuments/Library.java) | Puts the parts together: the pages, the search, and the model that writes. |
| [Demo.java](src/main/java/course/answersfromdocuments/Demo.java) | The staff handbook again. The library looks up the pages by itself, before the model answers. |
| [DemoTest.java](src/test/java/course/answersfromdocuments/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [LibraryTest.java](src/test/java/course/answersfromdocuments/LibraryTest.java) | The search with recorded places, and a pretended model that keeps what it was given. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Keeping the defaults without looking at them | Print once what the model really gets to read |
| Believing that no page means no answer | The library passes the question on without pages, and the model answers from memory. Check that yourself |
| Changing the order without an exam | Six questions with known answers are enough to see a difference as large as this one |

## When to use it, and when not

- **Yes:** Applications with documents that may grow
- **Yes:** When the sources should be shown
- **No:** When you do not know yet how it works: build it by hand once, it takes an hour

## Try it yourself

1. The question about the hotel is still wrong. How do you find out whose fault it is?

   <details><summary>Answer</summary>

   Look at the pages: number eleven was found, and the price is on it. So it was the model. The Spring AI form of this project puts the pages next to the rules instead, and then the hotel is right, too.

   </details>

2. Why is it a problem that the assistant knows the capital of France?

   <details><summary>Answer</summary>

   It shows that it also answers without the handbook. The next question might be about the holidays of the company.

   </details>

3. How would you let several departments search only their own pages?

   <details><summary>Answer</summary>

   Give each page a note with the department, and use a filter in the search.

   </details>

## Sources

- LangChain4j, docs.langchain4j.dev. The company and its handbook are invented. The answers come from Qwen3 and are quoted as they came. A larger model depends less on the order.

## The same, written in another way

- [05-answers-from-documents-v1](../05-answers-from-documents-v1): plain Java
- [05-answers-from-documents-v3](../05-answers-from-documents-v3): with Spring AI

---

Answers from your own documents. [All projects](../../index.md)
