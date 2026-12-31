# Answers from Documents with Spring AI

**The handbook moves to a Spring team. One helper looks up the pages, another place for them brings all six answers, and the page for managers stays a secret.**

![you cannot talk to a lock](docs/images/a-polite-trick.svg)

In Spring AI, looking up is a helper that is plugged into each call, an advisor. There is a ready-made one, and it is easy to write one of your own.

This project needs both. The ready-made one gets five of six answers right, and our own gets all of them. And it answers a question that comes up in every company sooner or later: what if not everybody may read everything?

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Answers from Documents](../../../ai-python/13-ai-engineering/07-answers-from-documents-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/07-answers-from-documents-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **advisor** | a helper that is plugged in, and works before and after each call |
| **vector store** | keeps texts with their places on the map |
| **filter expression** | a strict condition, written as a short text |
| **prompt injection** | somebody tries to talk the model out of its rules |
| **least privilege** | everybody only gets to see what they need |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One question to n pages | O(n), and one call | O(n), and one call | O(n), and one call |
| Right, of six | 6, with the pages next to the rules | 5, with the ready-made helper | 0, without the handbook |
| Secrets | safe, with a filter in the search | safe, with a filter in the search | talked out of the model, if only the prompt forbids it |

The simple rival is a separate handbook for the managers. With two groups, that is easy and very safe. With twenty groups, nobody can keep track any more.

## The code

From [Library.java](src/main/java/course/answersfromdocuments/Library.java):

```java
static VectorStore store(String address, List<Page> pages) {
    var map = OllamaEmbeddingModel.builder().ollamaApi(OllamaApi.builder().baseUrl(address).build())
            .options(OllamaEmbeddingOptions.builder().model("all-minilm").build()).build();
    var store = SimpleVectorStore.builder(map).build();
    store.add(pages.stream().map(p -> new Document("page-" + p.number(), "Page %d, %s: %s".formatted(p.number(), p.title(), p.text()),
            Map.of("page", p.number(), "readers", p.readers()))).toList());
    return store;
}
```

From [PagesNextToRules.java](src/main/java/course/answersfromdocuments/PagesNextToRules.java):

```java
@Override
public ChatClientRequest before(ChatClientRequest request, AdvisorChain chain) {
    var search = SearchRequest.from(near).query(request.prompt().getUserMessage().getText());
    if (request.context().get(QuestionAnswerAdvisor.FILTER_EXPRESSION) instanceof String filter) {
        search.filterExpression(filter);                              // the rights count while searching
    }
    List<Document> pages = store.similaritySearch(search.build());
    String text = pages.stream().map(Document::getText).collect(Collectors.joining("\n"));
    return request.mutate()
            .prompt(request.prompt().augmentSystemMessage(rules -> rules.mutate().text(rules.getText() + "\n\n" + text).build()))
            .context(QuestionAnswerAdvisor.RETRIEVED_DOCUMENTS, pages).build();
}
```

From [Library.java](src/main/java/course/answersfromdocuments/Library.java):

```java
/** Managers may read everything, and everybody else only the common pages. */
static Answer ask(ChatClient assistant, String question, boolean manager) {
    var response = assistant.prompt().user(question)
            .advisors(a -> {
                if (!manager) {
                    a.param(QuestionAnswerAdvisor.FILTER_EXPRESSION, "readers == 'all'");
                }
            }).call().chatClientResponse();
    var pages = (List<?>) response.context().get(QuestionAnswerAdvisor.RETRIEVED_DOCUMENTS);
    return new Answer(response.chatResponse().getResult().getOutput().getText().strip(),
            pages.stream().map(d -> ((Number) ((Document) d).getMetadata().get("page")).intValue()).toList());
}
```

| File | What is in it |
| --- | --- |
| [Handbook.java](src/main/java/course/answersfromdocuments/Handbook.java) | The staff handbook of an invented company. One page is only for the managers. |
| [Library.java](src/main/java/course/answersfromdocuments/Library.java) | Puts the parts together, which Spring Boot would normally do. |
| [PagesNextToRules.java](src/main/java/course/answersfromdocuments/PagesNextToRules.java) | A helper at the door: before each call it looks up the pages, and adds them to the rules. |
| [Demo.java](src/main/java/course/answersfromdocuments/Demo.java) | The staff handbook once more, for a team that works with Spring. Not everybody may read every page. |
| [DemoTest.java](src/test/java/course/answersfromdocuments/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [LibraryTest.java](src/test/java/course/answersfromdocuments/LibraryTest.java) | The assistant of Spring AI, with the recorded answers of the real models. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Writing a secret into the prompt and forbidding the model to tell it | What the model has read, it can give away. Do not let it read it |
| Taking the role from the question | Whoever writes, I am a manager, is not one yet. The role comes from the login |
| Testing only one wording | Asked how high the pay rises are, this small model refused, and asked how much the pay rise is, it answered. People ask in many ways, so test several |
| Changing two things at once | We changed only the place of the pages, so we know what helped |
| Writing your own helper at once | Try the ready-made one first, and measure |

## When to use it, and when not

- **Yes:** Spring applications with documents
- **Yes:** When different people may read different pages
- **No:** Small programs without Spring

## Try it yourself

1. A new page is only for the works council. What do you have to change?

   <details><summary>Answer</summary>

   The page gets another mark for its readers, and the condition has to know the new group. The model does not notice any of it.

   </details>

2. Why does the assistant not simply say, this page is not for you?

   <details><summary>Answer</summary>

   Then the colleague would know that there is such a page. Sometimes this alone is a secret.

   </details>

3. How would you test that nothing ever leaks?

   <details><summary>Answer</summary>

   Ask many questions as a normal colleague, and check in ordinary Java that no secret page is ever among the ones that were read.

   </details>

## Sources

- Spring AI, docs.spring.io/spring-ai. The company and its handbook are invented. The answers come from Qwen3 and are quoted as they came.

## The same, written in another way

- [05-answers-from-documents-v1](../05-answers-from-documents-v1): plain Java
- [05-answers-from-documents-v2](../05-answers-from-documents-v2): with a library

---

Answers from your own documents. [All projects](../../index.md)
