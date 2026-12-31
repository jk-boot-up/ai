# Embedding Search with LangChain4j

**The cookbook gets a store for its map. Now a wish can have real conditions, and nobody gets beef who asked for a dinner without meat.**

![facts are strict, meaning is a feeling](docs/images/a-note-on-every-recipe.svg)

By hand, the search was a loop over a list. LangChain4j has a ready part for that, an embedding store. It keeps the texts, their places on the map, and facts about each of them.

The facts are what makes it really useful. Meaning is a feeling, and conditions are strict. Together, they repair the biggest weakness of the search by meaning.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Embedding Search](../../../ai-python/13-ai-engineering/04-embedding-search-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/04-embedding-search-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **embedding store** | keeps texts together with their places on the map |
| **text segment** | a piece of text, with facts about it |
| **metadata** | facts about a text, such as the time or the author |
| **filter** | a strict condition on those facts |
| **score** | how well a hit fits, from 0 to 1 |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One search among n texts | O(n) | O(n) | O(n): this store compares with every text |
| Space | O(n) | O(n) | O(n), in memory and in the file |
| Conditions | always kept | always kept | nothing is left, if they are too strict |

The simple rival is the loop from the plain Java form. The library adds filters and saving. For more than some ten thousand texts, you would use a real database, behind the same interface.

## The code

From [Cookbook.java](src/main/java/course/embeddingsearch/Cookbook.java):

```java
/** Puts all recipes on the map. */
public static Cookbook of(EmbeddingModel model, List<Recipe> recipes) {
    var store = new InMemoryEmbeddingStore<TextSegment>();
    var texts = recipes.stream().map(r -> TextSegment.from(r.name() + ". " + r.text(), Metadata.from(Map.of("name", r.name(), "minutes", r.minutes(), "meat", r.meat() ? "yes" : "no")))).toList();
    store.addAll(model.embedAll(texts).content(), texts);
    return new Cookbook(model, store);
}
```

```java
/** The best recipes that fit well enough. */
public List<Hit> find(String wish, int count, double enough) {
    return find(wish, count, enough, null);
}
```

```java
static Filter readyIn(int minutes) {
    return metadataKey("minutes").isLessThanOrEqualTo(minutes);
}
```

| File | What is in it |
| --- | --- |
| [Cookbook.java](src/main/java/course/embeddingsearch/Cookbook.java) | The cookbook with LangChain4j: a store keeps the texts, their places on the map, and facts about them. |
| [Recipes.java](src/main/java/course/embeddingsearch/Recipes.java) | A small cookbook. |
| [Demo.java](src/main/java/course/embeddingsearch/Demo.java) | The cookbook again, with a store that also knows how long each dish takes. |
| [CookbookTest.java](src/test/java/course/embeddingsearch/CookbookTest.java) | The store, with the recorded places of the real model. |
| [DemoTest.java](src/test/java/course/embeddingsearch/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Writing conditions into the wish | The map overhears the word without. Make a filter out of it |
| Comparing the numbers of two libraries | This one counts from zero to one, where a half means nothing in common. By hand, that was zero |
| Filtering afterwards | If you fetch the two best ones first and filter then, nothing may be left. The store filters before it chooses |

## When to use it, and when not

- **Yes:** Searches with facts: price, time, date, rights
- **Yes:** As long as everything fits into memory
- **No:** Millions of texts: use a database for that

## Try it yourself

1. Combine both conditions: without meat, and ready in half an hour. What is the best dish?

   <details><summary>Answer</summary>

   Filters can be joined with and. Use LIVE=1 only if your wish is new; the filter itself needs no model.

   </details>

2. Who sets the fact that there is meat in a dish?

   <details><summary>Answer</summary>

   Somebody has to do it, once for each recipe. A language model can suggest it, but for allergies, a person should check.

   </details>

3. Why is the score of the bicycle 0.54, and not almost zero, as by hand?

   <details><summary>Answer</summary>

   The library adds one and divides by two. So 0.07 becomes about 0.54.

   </details>

## Sources

- LangChain4j, docs.langchain4j.dev. The recipes are invented. The map of meanings comes from all-MiniLM. All scores are measured.

## The same, written in another way

- [01-embedding-search-v1](../01-embedding-search-v1): plain Java

---

Answers from your own documents. [All projects](../../index.md)
