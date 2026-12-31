# Vector Index with Lucene

**The photos move into a real search engine that is simply a Java library. It walks from photo to photo like through a town, and also knows which country they are from.**

![big jumps first, then small steps](docs/images/asking-the-way-through-the-town.svg)

Lucene is a search engine as a Java library. Many well-known search servers are built on it. It keeps its index in a folder on the disk, and needs no server at all.

For places on the map of meanings, it does not use drawers but a net of paths. This project measures how much it finds, and shows why a condition belongs into the search and not behind it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Vector Index](../../../ai-python/13-ai-engineering/05-vector-index-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/05-vector-index-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 11 seconds and about 140 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **HNSW** | the net of paths, with a motorway level on top and small streets below |
| **graph** | points with connections between them |
| **effort** | how many good candidates are kept in view while walking |
| **pre-filtering** | the condition already counts while searching |
| **post-filtering** | whatever does not fit is thrown away afterwards |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One search among n places | about O(log n) steps | about O(log n), more with more effort | O(n), for example with a very rare condition |
| Building the net | O(n log n) | O(n log n) | slower, the more connections each place gets |
| Space | O(n) | O(n) | O(n), plus the connections |

The simple rival is the cabinet with drawers from the plain Java form. It is easier to understand and quicker to build. The net usually finds more with fewer comparisons.

## The code

From [PhotoIndex.java](src/main/java/course/vectorindex/PhotoIndex.java):

```java
/** Writes every photo with its number, its country and its place on the map. */
public static void write(Path path, float[][] places, String[] countries) throws IOException {
    try (var folder = FSDirectory.open(path); var writer = new IndexWriter(folder, new IndexWriterConfig())) {
        for (int i = 0; i < places.length; i++) {
            var photo = new Document();
            photo.add(new StoredField("number", i));
            photo.add(new StringField("country", countries[i], Field.Store.NO));
            photo.add(new KnnFloatVectorField("place", places[i], VectorSimilarityFunction.DOT_PRODUCT));
            writer.addDocument(photo);
        }
        writer.forceMerge(1);
    }
}
```

```java
/** The numbers of the nearest photos. With a larger effort, fewer are missed. */
public List<Integer> search(float[] place, int count, int effort) throws IOException {
    return numbers(new KnnFloatVectorQuery("place", place, effort), count);
}
```

| File | What is in it |
| --- | --- |
| [PhotoIndex.java](src/main/java/course/vectorindex/PhotoIndex.java) | The photos in an index of Lucene, in a folder on the disk. |
| [Photos.java](src/main/java/course/vectorindex/Photos.java) | Invented places on a map of meanings, for a huge collection of holiday photos. Similar motifs form little clouds. |
| [Demo.java](src/main/java/course/vectorindex/Demo.java) | The holiday photos again, in the index of a search engine that comes as a library. |
| [DemoTest.java](src/test/java/course/vectorindex/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [PhotoIndexTest.java](src/test/java/course/vectorindex/PhotoIndexTest.java) | The index of Lucene, with few enough photos to check everything. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Filtering after the search | Of ten hits, only one was left here. Give the condition to the search |
| Writing in many small portions and never tidying up | Then there are many small nets, and all of them have to be searched |
| Not checking what is missed | Compare a sample with the exact way, as before |
| Taking a server at once | For one application, the library is often enough |

## When to use it, and when not

- **Yes:** Up to some millions of texts, inside one Java application
- **Yes:** Searches by meaning, by words and by facts in one place
- **No:** When several applications write at the same time: then a server or a database is better

## Try it yourself

1. Why is only about a quarter to be expected when we filter afterwards?

   <details><summary>Answer</summary>

   There are four countries, evenly mixed. So of ten hits, two or three are from Japan on average. Here it was just one.

   </details>

2. What would happen with a country that has only three photos?

   <details><summary>Answer</summary>

   Filtered while searching, all three are found. Afterwards, most likely none.

   </details>

3. Lucene also searches for words. What could you do with both together?

   <details><summary>Answer</summary>

   Join the two results. The project about better retrieval does exactly that.

   </details>

## Sources

- Apache Lucene, lucene.apache.org. The photos are invented places with 32 numbers each. The results are compared with the exact search for 100 questions.

## The same, written in another way

- [04-vector-index-v1](../04-vector-index-v1): plain Java

---

Answers from your own documents. [All projects](../../index.md)
