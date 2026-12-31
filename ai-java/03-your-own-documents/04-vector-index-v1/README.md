# Vector Index

**Among a hundred thousand photos, somebody looks for similar ones. With drawers, 1,668 comparisons are enough instead of a hundred thousand, and hardly anything is missed.**

![a lot of speed, for a tiny loss](docs/images/open-only-a-few.svg)

A search by meaning compares the question with every text. With a hundred thousand of them, this becomes slow, and with many millions, it is impossible.

An index sorts the places on the map into drawers, and opens only a few of them for each question. That is a deal: a lot of speed for a little accuracy. This project builds such an index in plain Java, and measures the deal exactly.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Vector Index](../../../ai-python/13-ai-engineering/05-vector-index-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/05-vector-index-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 18 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **vector index** | a structure that finds near places without looking at all of them |
| **approximate search** | very fast, and it may miss a few |
| **cluster** | a cloud of places that lie close together, here a drawer |
| **k-means** | a method that finds such clouds by itself |
| **recall** | how many of the really best ones were found |
| **heap** | a structure that always has the smallest one at the front, here Java's PriorityQueue |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| One search among n places, with k drawers and p of them open | O(k + n p / k) | O(k + n p / k), so about the square root of n if k is chosen well | O(n), when everything lies in one drawer |
| Building it, with r rounds | O(n k r) | O(n k r) | O(n k r) |
| Space | O(n) | O(n) | O(n) |

The simple rival is to look at everything. Up to some ten thousand texts, that is fast enough in Java, always exact, and needs no building.

## The code

From [Index.java](src/main/java/course/vectorindex/Index.java):

```java
/** Compares only with the places in the nearest drawers. */
public Result search(float[] question, int count, int open) {
    int[] all = IntStream.range(0, labels.length).toArray();
    int[] candidates = best(labels, question, all, open).stream().flatMapToInt(d -> Arrays.stream(drawers[d])).toArray();
    return new Result(best(places, question, candidates, count), labels.length + candidates.length);
}
```

```java
/** Keeps only the best few while it walks through the candidates once. The worst of them is always at the front. */
private static List<Integer> best(float[][] places, float[] question, int[] candidates, int count) {
    var few = new PriorityQueue<Near>(Comparator.comparingDouble(Near::similarity));
    for (int i : candidates) {
        double similarity = product(question, places[i]);
        if (few.size() < count) {
            few.add(new Near(i, similarity));
        } else if (similarity > few.peek().similarity()) {
            few.poll();
            few.add(new Near(i, similarity));
        }
    }
    return few.stream().sorted(Comparator.comparingDouble(Near::similarity).reversed()).map(Near::number).toList();
}
```

```java
private int nearest(float[] place) {
    int best = 0;
    double most = -2;
    for (int d = 0; d < labels.length; d++) {
        double similarity = product(place, labels[d]);
        if (similarity > most) {
            most = similarity;
            best = d;
        }
    }
    return best;
}
```

| File | What is in it |
| --- | --- |
| [Index.java](src/main/java/course/vectorindex/Index.java) | Sorts all places into drawers. A search only opens the drawers that lie nearest to the question. |
| [Photos.java](src/main/java/course/vectorindex/Photos.java) | Invented places on a map of meanings, for a huge collection of holiday photos. Similar motifs form little clouds. |
| [Demo.java](src/main/java/course/vectorindex/Demo.java) | A hundred thousand holiday photos, and somebody wants to see similar ones at once. |
| [DemoTest.java](src/test/java/course/vectorindex/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [IndexTest.java](src/test/java/course/vectorindex/IndexTest.java) | The drawers, with few enough places to check everything. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| An index for a thousand texts | It only makes things more complicated. First measure whether you are too slow at all |
| Speed without measuring what is missed | Compare with the exact search for a sample of questions |
| Sorting everything to find the best ten | Keep only ten while you walk through. That is much less work |
| Never building it again | When many new texts arrive, the drawers no longer fit |

## When to use it, and when not

- **Yes:** From some hundred thousand texts or pictures
- **Yes:** When a small loss does not matter
- **No:** When nothing at all may be missed, for example with legal documents

## Try it yourself

1. With a thousand drawers, one search takes more comparisons than with three hundred. Why?

   <details><summary>Answer</summary>

   All labels have to be compared as well. With a thousand drawers, that alone is a thousand comparisons.

   </details>

2. How many drawers would you take for a million photos?

   <details><summary>Answer</summary>

   Around a thousand, the square root. Then the labels and the content of a drawer take about the same effort.

   </details>

3. Which photos are missed when only one drawer is open?

   <details><summary>Answer</summary>

   Those near the border. Their neighbours lie in the drawer next to it.

   </details>

## Sources

- The photos are invented places on a map with 32 numbers each, in 300 clouds of different density. Real maps have more numbers. All comparisons are counted.

## The same, written in another way

- 04-vector-index-v2: with a library, not written yet

---

Answers from your own documents. [All projects](../../index.md)
