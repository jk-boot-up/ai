# Better Retrieval

**One search knows every article number, and the other one understands what is meant. Joined together, they find 15 of 16 pages. And an expensive judge does not help at all.**

![together better than each alone](docs/images/fifteen-of-sixteen.svg)

The search by meaning is wonderful, until somebody asks for the BX-210 and gets the BX-220. The old search for words is wonderful, until somebody uses other words. Each of them is good where the other one is weak.

This project joins both, with Lucene for the words and a small model for the meaning. Then it lets a language model take a second look, and measures honestly whether that was worth it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Better Retrieval](../../../ai-python/13-ai-engineering/08-better-retrieval-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/08-better-retrieval-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **hybrid search** | searching for words and by meaning at the same time |
| **BM25** | how Lucene counts words: rare ones count much more than frequent ones |
| **reciprocal rank fusion** | joining lists by their ranks, not by their points |
| **reranking** | a second, closer look at the first few results |
| **stop words** | small words that are everywhere, such as the and of |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| In first place, of 16 | 15, joined | 13, by meaning | 12, by words |
| One question to n pages | O(n) for the meaning, and very little for the words | O(n) | O(n), and a call to the large model for the judge |
| Joining two lists of k results | O(k log k) | O(k log k) | O(k log k) |

The simple rival is each search on its own. The search by meaning had every right page among the first three. If you give three pages to the model anyway, it may be enough.

## The code

From [BothFinder.java](src/main/java/course/betterretrieval/BothFinder.java):

```java
@Override
public List<Integer> find(String question, int count) {
    var points = new HashMap<Integer, Double>();
    for (Finder finder : finders) {
        List<Integer> found = finder.find(question, DEEP);
        for (int rank = 0; rank < found.size(); rank++) {
            points.merge(found.get(rank), 1.0 / (CALM + rank), Double::sum);
        }
    }
    return points.entrySet().stream().sorted(Map.Entry.<Integer, Double>comparingByValue(Comparator.reverseOrder()).thenComparing(Map.Entry.comparingByKey()))
            .limit(count).map(Map.Entry::getKey).toList();
}
```

From [WordFinder.java](src/main/java/course/betterretrieval/WordFinder.java):

```java
@Override
public List<Integer> find(String question, int count) {
    var words = new LinkedHashSet<>(List.of(question.toLowerCase(Locale.ROOT).split("[^a-z0-9]+")));
    var query = new BooleanQuery.Builder();
    words.removeAll(SMALL);
    words.forEach(w -> query.add(new TermQuery(new Term("text", w)), BooleanClause.Occur.SHOULD));
    try {
        var numbers = new ArrayList<Integer>();
        for (var hit : searcher.search(query.build(), count).scoreDocs) {
            numbers.add(searcher.storedFields().document(hit.doc).getField("number").numericValue().intValue());
        }
        return numbers;
    } catch (IOException e) {
        throw new UncheckedIOException(e);
    }
}
```

From [Judge.java](src/main/java/course/betterretrieval/Judge.java):

```java
/** The chosen page moves to the front. Everything else stays in the order of the fast search. */
@Override
public List<Integer> find(String question, int count) {
    List<Integer> found = fast.find(question, Math.max(few, count));
    List<Integer> best = found.stream().limit(few).toList();
    String list = best.stream().map(pages::get).collect(Collectors.joining("\n"));
    String said = model.chat(SystemMessage.from("Which of these pages answers the question of the customer? Write only the name of the page, which stands before the colon.\n\n" + list),
            UserMessage.from(question)).aiMessage().text().strip();
    List<Integer> named = best.stream().filter(p -> said.startsWith(Shelf.name(p))).toList();
    if (named.isEmpty()) {
        return found.stream().limit(count).toList();                  // no usable answer: keep the order
    }
    var order = new ArrayList<>(found);
    order.remove(named.getFirst());
    order.addFirst(named.getFirst());
    return order.stream().limit(count).toList();
}
```

| File | What is in it |
| --- | --- |
| [BothFinder.java](src/main/java/course/betterretrieval/BothFinder.java) | Joins two searches. Only the rank counts, because their numbers cannot be compared. |
| [Finder.java](src/main/java/course/betterretrieval/Finder.java) | Finds pages for a question. The numbers of the best pages come first. |
| [Judge.java](src/main/java/course/betterretrieval/Judge.java) | Takes the best few pages of a fast search, and lets a language model choose between them. |
| [MeaningFinder.java](src/main/java/course/betterretrieval/MeaningFinder.java) | Searches by meaning, on the map that a small model draws. |
| [Shelf.java](src/main/java/course/betterretrieval/Shelf.java) | The help pages of an invented tool shop, and real questions of customers with the page that answers them. |
| [WordFinder.java](src/main/java/course/betterretrieval/WordFinder.java) | Searches for words with Lucene. Rare words count much more than frequent ones. |
| [Demo.java](src/main/java/course/betterretrieval/Demo.java) | Customers of a tool shop ask with exact numbers, or with other words. One search alone is not good at both. |
| [DemoTest.java](src/test/java/course/betterretrieval/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [FinderTest.java](src/test/java/course/betterretrieval/FinderTest.java) | Searching for words, joining, and judging. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Adding up the points of both searches | They count in different ways. Only compare the ranks |
| Judging with a model that is too small | Here, it did not get a single question more right, and costs a call each time |
| Collecting only questions that suit you | Ask the same for every machine, or you deceive yourself |
| Leaving small words in the search | Then the word it finds half of the shop |

## When to use it, and when not

- **Yes:** Texts with numbers, names or codes, and customers who ask freely
- **No:** When one search alone already passes your exam

## Try it yourself

1. The question about the big machine is right by meaning, and wrong when joined. How can that happen?

   <details><summary>Answer</summary>

   The words push another page up, because they share a word like machine. Joining helps on average, not in every single case.

   </details>

2. How would you make sure that an exact article number always wins?

   <details><summary>Answer</summary>

   Look for such numbers with ordinary Java first. If exactly one page has it, take that one.

   </details>

3. When could the judge be worth it?

   <details><summary>Answer</summary>

   With a larger model, or with one that was trained for exactly this job. The exam will tell.

   </details>

## Sources

- The shop and its pages are invented. The words are searched by Apache Lucene, the meaning comes from all-MiniLM, and the judge is Qwen3. All results are counted.

---

Answers from your own documents. [All projects](../../index.md)
