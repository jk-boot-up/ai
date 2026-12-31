# Splitting Documents

**The manual of a coffee machine is cut into pieces. Cut with a ruler, half of the answers are torn apart. Cut at the headings, almost all stay whole.**

![what belongs together stays together](docs/images/the-author-has-already-cut.svg)

A search by meaning finds pieces of text. But who decides what a piece is? This boring question often matters more than the choice of the model.

Here, one manual is cut in three ways, and then takes an exam. For six questions, the search must find a piece that contains the complete answer. One piece of advice that is found everywhere turns out to be harmful here.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)
- **The theory behind it, in the Python course:** [Splitting Documents](../../../ai-python/13-ai-engineering/06-splitting-documents-v1/README.md), also as [an animation](../../../ai-python/13-ai-engineering/06-splitting-documents-v1/docs/animation.html)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **chunk** | the usual word for such a piece of text |
| **overlap** | the end of one piece is repeated at the start of the next one |
| **splitter** | the part of the program that cuts |
| **recall** | how often the right thing is found |
| **structure** | what the author has already divided: chapters, headings, paragraphs |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Cutting a text of n letters | O(n) | O(n) | O(n) |
| Complete answers, of six | 5, by headings | 4, by sentences | 0, with a ruler of 100 letters |
| Pieces to be searched | few and large | in between | many tiny ones |

The simple rival is no cutting at all. A short manual can be given to the language model as a whole. That is right as long as it fits, and as long as reading everything each time is not too expensive.

## The code

From [Splitter.java](src/main/java/course/splittingdocuments/Splitter.java):

```java
/** Whole sentences, up to a certain length. The last sentences of a piece are repeated in the next one. */
public static List<String> bySentences(String text, int size, int repeated) {
    var sentences = List.of(text.replaceAll("#[^\n]*\n", "").strip().split("(?<=[.!?])\\s+"));
    var pieces = new ArrayList<String>();
    var piece = new ArrayList<String>();
    for (String sentence : sentences) {
        if (!piece.isEmpty() && String.join(" ", piece).length() + sentence.length() > size) {
            pieces.add(String.join(" ", piece));
            piece = new ArrayList<>(piece.subList(Math.max(0, piece.size() - repeated), piece.size()));
        }
        piece.add(sentence);
    }
    pieces.add(String.join(" ", piece));
    return pieces;
}
```

```java
/** One piece for each chapter, with its heading. A chapter that is too long is cut by sentences, and each part keeps the heading. */
public static List<String> byHeadings(String text, int size) {
    var pieces = new ArrayList<String>();
    for (String chapter : text.strip().split("(?m)^# ")) {
        if (!chapter.isBlank()) {
            String[] parts = chapter.split("\n", 2);
            for (String piece : bySentences(parts[1], size, 0)) {
                pieces.add(parts[0].strip() + ": " + piece);
            }
        }
    }
    return pieces;
}
```

From [Exam.java](src/main/java/course/splittingdocuments/Exam.java):

```java
public long right(List<Question> questions) {
    return questions.stream().filter(q -> complete(find(q.text()), q)).count();
}
```

| File | What is in it |
| --- | --- |
| [Exam.java](src/main/java/course/splittingdocuments/Exam.java) | Checks whether the piece that is found also contains the whole answer. |
| [Manual.java](src/main/java/course/splittingdocuments/Manual.java) | The manual of a coffee machine, and questions about it. Everything is invented. |
| [Splitter.java](src/main/java/course/splittingdocuments/Splitter.java) | Three ways to cut a long text into pieces. |
| [Demo.java](src/main/java/course/splittingdocuments/Demo.java) | The manual of a coffee machine is cut into pieces, so that a search can find the right one. |
| [DemoTest.java](src/test/java/course/splittingdocuments/DemoTest.java) | The demo has to print exactly what the documents and the animation quote. |
| [SplitterTest.java](src/test/java/course/splittingdocuments/SplitterTest.java) | All three ways of cutting. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Cutting without looking at the document | Read a few pages first. The author has often divided it already |
| Repeating sentences because everybody does | Here it made things worse. Try it with your own questions |
| Pieces without their heading | Then nobody knows what they are about |
| Never looking at the pieces | Print ten of them. You see most problems at once |

## When to use it, and when not

- **Yes:** Before each search in long documents
- **No:** Short texts, such as recipes or single questions with their answers: they are pieces already

## Try it yourself

1. The question about the first coffee still finds the wrong piece. What could help?

   <details><summary>Answer</summary>

   Take the two best pieces instead of one. Or add words to the heading, such as: before the first coffee.

   </details>

2. How would you cut a table with prices?

   <details><summary>Answer</summary>

   By rows, and each row keeps the headings of the columns.

   </details>

3. Why is the exam unfair to the single large piece?

   <details><summary>Answer</summary>

   It is unfair in its favour: one piece always contains everything. With a manual of three hundred pages, it would not fit any more.

   </details>

## Sources

- The manual and the questions are invented. The map of meanings comes from all-MiniLM. All results are counted.

---

Answers from your own documents. [All projects](../../index.md)
