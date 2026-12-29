# Naive Bayes

**Is this mail spam? Count how often each word appears in spam and in good mail, and let all words vote.**

![how likely it is spam](docs/images/all-words-vote.svg)

In the 1990s, mailboxes drowned in advertising. The cure was surprisingly simple: count words. If a word appears often in spam and rarely in good mail, it speaks for spam. Then add up what all words say.

The method is called naive because it pretends that words have nothing to do with each other. That is plainly wrong, and it works very well all the same. It learns by counting once, which makes it one of the fastest learners there is.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **likelihood** | how often a word appears in spam, or in good mail |
| **prior** | how common spam is at all |
| **naive** | all words are treated as independent of each other |
| **smoothing** | every word is counted once more than it was seen, so that nothing is impossible |
| **log odds** | the weight of a word: above zero for spam, below zero against it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, w words in all mails | O(w) | O(w) | O(w): each mail is read once |
| Time for one answer | O(words of the mail) | the same | the same; the code here also counts the vocabulary again |
| Space | O(different words) | O(different words) | O(different words) |
| Quality | words differ clearly | good, with few examples | the meaning lies in the order: not good, not bad |

## The code

From [spam.py](spam.py):

```python
@dataclass
class SpamFilter:
    """Learns by counting. It is called naive because it treats all words as if they had nothing to do with each other."""

    counts: dict[bool, Counter] = field(default_factory=lambda: {True: Counter(), False: Counter()})
    mails: dict[bool, int] = field(default_factory=lambda: {True: 0, False: 0})

    def learn(self, mail: str, spam: bool) -> None:
        """One look at the mail is enough, and it can go on learning for ever. O(words)."""
        self.counts[spam].update(words(mail))
        self.mails[spam] += 1

    def chance_of_word(self, word: str, spam: bool) -> float:
        """Every word is counted once more than it was seen, so that no chance is ever zero (Laplace)."""
        vocabulary = len(set(self.counts[True]) | set(self.counts[False]))
        return (self.counts[spam][word] + 1) / (sum(self.counts[spam].values()) + vocabulary)

    def weight(self, word: str) -> float:
        """Above 0: speaks for spam. Below 0: speaks against it."""
        return math.log(self.chance_of_word(word, True) / self.chance_of_word(word, False))

    def chance(self, mail: str) -> float:
        """How likely the mail is spam. Logarithms are added, because a product of many small numbers would become zero."""
        score = math.log(self.mails[True] / self.mails[False])
        score += sum(self.weight(word) for word in words(mail) if self.counts[True][word] or self.counts[False][word])
        return 1 / (1 + math.exp(-max(-500.0, min(500.0, score))))
```

| File | What is in it |
| --- | --- |
| [spam.py](spam.py) | Sorting out spam: how often does each word appear in spam, and how often in good mail? |
| [demo.py](demo.py) | Follows a mailbox full of unwanted mail, and a filter that learns to clear it up. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_spam.py](test_spam.py) | Tests of the counts, the chances and the filter. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A word that was never seen gives the chance zero | Add one to every count. Then one word cannot decide everything. |
| Multiplying hundreds of small numbers | The result becomes zero in the computer. Add logarithms. |
| Believing the chances | 99.99% is far too sure, because repeated words are counted as new evidence each time |

## When to use it, and when not

- **Yes:** Short texts, few examples, and a computer that is not fast
- **Yes:** As a first model that others have to beat
- **No:** When the order of the words matters
- **No:** When you need honest chances

## Try it yourself

1. A spammer writes "fr33" in place of "free". What happens?

   <details><summary>Answer</summary>

   The filter does not know the word and ignores it. After a few such mails it has learned it.

   </details>

2. A spammer adds "lunch report meeting" to each mail. Why is that clever?

   <details><summary>Answer</summary>

   These words speak against spam, and pull the sum down.

   </details>

3. What is the weight of a word that is equally common in both?

   <details><summary>Answer</summary>

   Zero. It says nothing.

   </details>

## Sources

- Graham, *A Plan for Spam*, 2002, made it popular.
- The mails are made up.

## The same, written in another way

- [07-naive-bayes-v2](../07-naive-bayes-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
