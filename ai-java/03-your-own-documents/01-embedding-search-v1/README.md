# Embedding Search

**Somebody wants seafood, and the cookbook only knows a trout. A map of meanings brings the two together, with one call and a little arithmetic.**

![one small loop](docs/images/do-they-point-the-same-way.svg)

An ordinary search compares letters. An embedding search compares meanings. A small model turns each text into a list of numbers, a place on a map, and similar things lie close together.

This is the basis for everything in this chapter. Here it is written in plain Java: one call to the model, and one formula. The project also shows what such a map does not understand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Embedding Search](../../../ai-python/13-ai-engineering/04-embedding-search-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/04-embedding-search-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **embedding** | a place on the map of meanings, as a list of numbers |
| **vector** | another word for such a list of numbers |
| **cosine similarity** | how much two lists point in the same direction |
| **dimension** | how many numbers are in the list, here 384 |
| **semantic search** | searching by meaning instead of by letters |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One search among n texts with d numbers each | O(n d) | O(n d) | O(n d): every text is compared |
| Calls to the model | one for each wish | one for each wish | one for all texts, at the start |
| Space | O(n d) | O(n d) | O(n d): about 1.5 kilobytes for a text |

The simple rival is the search for words. It is unbeatable for names and numbers, for example when somebody looks for exactly the trout.

## The code

From [Meaning.java](src/main/java/course/embeddingsearch/Meaning.java):

```java
/** One list of numbers for each text. All texts travel in a single call. */
public List<float[]> of(List<String> texts) throws IOException, InterruptedException {
    String body = JSON.writeValueAsString(Map.of("model", "all-minilm", "input", texts));
    var request = HttpRequest.newBuilder(address).timeout(Duration.ofMinutes(1)).POST(BodyPublishers.ofString(body)).build();
    var response = client.send(request, BodyHandlers.ofString());
    if (response.statusCode() != 200) {
        throw new IOException("the model says " + response.statusCode() + ": " + response.body());
    }
    JsonNode lists = JSON.readTree(response.body()).get("embeddings");
    return List.of(JSON.treeToValue(lists, float[][].class));
}
```

```java
/** How much two lists point in the same direction: 1 is the same, 0 has nothing to do with each other. */
static double similarity(float[] a, float[] b) {
    double product = 0, lengthA = 0, lengthB = 0;
    for (int i = 0; i < a.length; i++) {
        product += a[i] * b[i];
        lengthA += a[i] * a[i];
        lengthB += b[i] * b[i];
    }
    return product / Math.sqrt(lengthA * lengthB);
}
```

From [Search.java](src/main/java/course/embeddingsearch/Search.java):

```java
/** The recipes nearest to the question. */
public List<Hit> byMeaning(String question, int count) throws IOException, InterruptedException {
    float[] place = meaning.of(List.of(question)).getFirst();
    return IntStream.range(0, recipes.size())
            .mapToObj(i -> new Hit(recipes.get(i), Meaning.similarity(place, places.get(i))))
            .sorted(Comparator.comparingDouble(Hit::similarity).reversed()).limit(count).toList();
}
```

| File | What is in it |
| --- | --- |
| [Meaning.java](src/main/java/course/embeddingsearch/Meaning.java) | Asks a small model where a text lies on the map of meanings. |
| [Recipes.java](src/main/java/course/embeddingsearch/Recipes.java) | A small cookbook. |
| [Search.java](src/main/java/course/embeddingsearch/Search.java) | Finds recipes, by their words or by their meaning. |
| [Demo.java](src/main/java/course/embeddingsearch/Demo.java) | A cookbook that understands what somebody feels like eating. |
| [DemoTest.java](src/test/java/course/embeddingsearch/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [SearchTest.java](src/test/java/course/embeddingsearch/SearchTest.java) | The mathematics by itself, and the search with the recorded places of the real model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Mixing two models | Each model draws a map of its own. The places of one mean nothing on the other |
| Putting everything on the map again for each question | Do it once, and keep it. Only the question is new |
| Believing every hit | There is always a nearest one, even for a bicycle |
| Hoping that it understands not and without | It mostly notices what a text is about. Conditions belong in ordinary code |

## When to use it, and when not

- **Yes:** Searching in texts of people who use other words than you
- **Yes:** As a first step before a language model answers
- **No:** Article numbers, names and exact terms
- **No:** Strict conditions, such as allergies

## Try it yourself

1. Why does a wish for something from India also find pancakes, when we search for words?

   <details><summary>Answer</summary>

   Because of the word from, which is in the text about pancakes. Such small words say nothing about the meaning.

   </details>

2. How many comparisons does a search among a million recipes need?

   <details><summary>Answer</summary>

   A million, with 384 multiplications each. A later project shows how to avoid that.

   </details>

3. How would you make sure that somebody with an allergy never gets the wrong dish?

   <details><summary>Answer</summary>

   Not with the map. Store the ingredients as fields, and filter with ordinary Java.

   </details>

## Sources

- The recipes are invented. The map of meanings comes from all-MiniLM, a small open model. All similarities are measured.

## The same, written in another way

- [01-embedding-search-v2](../01-embedding-search-v2): with a library

---

Answers from your own documents. [All projects](../../index.md)
