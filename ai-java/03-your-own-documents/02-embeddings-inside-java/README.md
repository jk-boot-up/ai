# Embeddings inside Java

**The search by meaning works on a boat, without internet, without a key and without a second program. The model is simply in a jar.**

![one program instead of two](docs/images/a-cookbook-on-a-boat.svg)

So far, the map of meanings came from a program next to ours. But the model behind it is small, and small models can run inside a Java program. You add a dependency, as for any other library, and that is all.

The runtime that makes it possible is called ONNX. It is used in a later chapter as well, for models that you have trained yourself.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Embedding Search](../../../ai-python/13-ai-engineering/04-embedding-search-v2/README.md), also as [an animation](../../../ai-python/13-ai-engineering/04-embedding-search-v2/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 550 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **in-process** | it runs inside your own program |
| **ONNX** | a file format for trained models, which many languages can use |
| **runtime** | the library that calculates such a model |
| **jar** | the file in which Java libraries are delivered |
| **multilingual model** | a model that has learned several languages |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Getting one place on the map | O(k) for a short text of k words | a few thousandths of a second | O(k squared) for a long text |
| Start of the program | the model is loaded once | about a second | again at each start |
| Download | none, it is in the build | about 170 MB of libraries, once | the same again for each server |

The simple rival is the model in a program of its own, as before. It is better when several applications share it, or when it needs a graphics card.

## The code

From [Cookbook.java](src/main/java/course/embeddingsinsidejava/Cookbook.java):

```java
public List<Hit> find(String wish, int count) {
    Embedding place = model.embed(wish).content();
    return IntStream.range(0, recipes.size())
            .mapToObj(i -> new Hit(recipes.get(i), CosineSimilarity.between(place, places.get(i))))
            .sorted(Comparator.comparingDouble(Hit::similarity).reversed()).limit(count).toList();
}
```

| File | What is in it |
| --- | --- |
| [Cookbook.java](src/main/java/course/embeddingsinsidejava/Cookbook.java) | Finds recipes by their meaning. It does not know where the model lives, and does not have to. |
| [Recipes.java](src/main/java/course/embeddingsinsidejava/Recipes.java) | A small cookbook. |
| [Demo.java](src/main/java/course/embeddingsinsidejava/Demo.java) | The cookbook works on a boat without internet: the model is inside the Java program. |
| [CookbookTest.java](src/test/java/course/embeddingsinsidejava/CookbookTest.java) | The real model, inside the test. Nothing is recorded or pretended here. |
| [DemoTest.java](src/test/java/course/embeddingsinsidejava/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Making a new model for each question | Loading takes far longer than calculating. Make one, and share it |
| Using it for a language that it does not know | This one learned from English. Take a multilingual model for other languages |
| Forgetting the size | The application becomes about 170 MB larger, and needs about 630 MB of memory. On a small server, that is noticeable |

## When to use it, and when not

- **Yes:** Desktop programs, tests, small servers
- **Yes:** Private texts that must not leave the program
- **No:** Large language models: they are too big for that
- **No:** Very many texts at once, where a graphics card would help

## Try it yourself

1. Which line of the cookbook would change if the model came over the network again?

   <details><summary>Answer</summary>

   None. Only the line in Demo that makes the model. The cookbook just knows the interface.

   </details>

2. Add recipes with Spanish names. Which wishes still work?

   <details><summary>Answer</summary>

   Words that look alike in both languages may work. Try it, this project calculates everything itself and needs no recording.

   </details>

3. Why is this a good choice for tests?

   <details><summary>Answer</summary>

   Nothing has to be started beforehand, and the result is always the same.

   </details>

## Sources

- The model is all-MiniLM, packed by the LangChain4j project and calculated by ONNX Runtime. The recipes are invented, and all similarities are measured.

---

Answers from your own documents. [All projects](../../index.md)
