"""The story of a mailbox full of unwanted mail."""

from course import bars, flow, step

TITLE = "Naive Bayes"
SUBTITLE = "Is this mail spam? Count how often each word appears in spam and in good mail, and let all words vote."
ABOUT = """
In the 1990s, mailboxes drowned in advertising. The cure was surprisingly simple: count words. If a word appears often in spam and rarely in good mail, it speaks for spam. Then add up what all words say.

The method is called naive because it pretends that words have nothing to do with each other. That is plainly wrong, and it works very well all the same. It learns by counting once, which makes it one of the fastest learners there is.
"""
WORDS = [("likelihood", "how often a word appears in spam, or in good mail"), ("prior", "how common spam is at all"), ("naive", "all words are treated as independent of each other"), ("smoothing", "every word is counted once more than it was seen, so that nothing is impossible"), ("log odds", "the weight of a word: above zero for spam, below zero against it")]
CODE = ["SpamFilter"]
CASES = [("Time to learn, w words in all mails", "O(w)", "O(w)", "O(w): each mail is read once"), ("Time for one answer", "O(words of the mail)", "the same", "the same; the code here also counts the vocabulary again"), ("Space", "O(different words)", "O(different words)", "O(different words)"), ("Quality", "words differ clearly", "good, with few examples", "the meaning lies in the order: not good, not bad")]
MISTAKES = [("A word that was never seen gives the chance zero", "Add one to every count. Then one word cannot decide everything."), ("Multiplying hundreds of small numbers", "The result becomes zero in the computer. Add logarithms."), ("Believing the chances", "99.99% is far too sure, because repeated words are counted as new evidence each time")]
USE = ["Short texts, few examples, and a computer that is not fast", "As a first model that others have to beat"]
AVOID = ["When the order of the words matters", "When you need honest chances"]
EXERCISES = [("A spammer writes \"fr33\" in place of \"free\". What happens?", "The filter does not know the word and ignores it. After a few such mails it has learned it."), ("A spammer adds \"lunch report meeting\" to each mail. Why is that clever?", "These words speak against spam, and pull the sum down."), ("What is the weight of a word that is equally common in both?", "Zero. It says nothing.")]
SOURCES = ["Graham, *A Plan for Spam*, 2002, made it popular.", "The mails are made up."]
HERO = 2


def steps():
    return [
        step("Counting words", "A mailbox full of rubbish",
             """You open your mailbox, and it is full of rubbish. Win money now! Cheap pills! In between, somewhere, is the mail about lunch. How could a program throw the rubbish away? Your first idea may be to write rules: if it says money, delete it. But your sister also writes about money, for the trip. So let us count. We take eight spam mails and eight good ones. The word money appears five times in spam, and once in good mail. The word lunch appears three times in good mail, and never in
             spam.""", dict(type="grid", rows=[["4", "1"], ["5", "1"], ["4", "0"], ["0", "3"], ["0", "2"]], row_labels=["free", "money", "now", "lunch", "report"], col_labels=["in spam", "in good mail"], cell_w=120, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad", "3,1": "ok", "4,1": "ok"}), "how often each word appears"),
        step("What each word says", "Every word gets a weight",
             """From these counts, each word gets a weight. If it is more common in spam, the weight is above zero. If it is more common in good mail, it is below zero. Free gets plus zero point nine. Money gets plus one point one. Lunch gets minus one point four. A small word like you is found everywhere, and gets almost zero, because it tells us nothing. So no word is forbidden, and no word is a free pass. Each one just puts a small weight on the scale, on the left or on the right.""",
             bars([("prize", 1.1, "bad", "+1.1"), ("free", .9, "bad", "+0.9"), ("you", -.3, None, "-0.3"), ("lunch", -1.4, "ok", "-1.4"), ("the", -1.6, "ok", "-1.6")], w=280), "above zero speaks for spam"),
        step("A new mail", "All words vote",
             """A new mail arrives: free prize for you. We add up the weights. Free and prize speak for spam. For and you speak a little against it. The sum is clearly above zero, and the filter says: spam, with eighty percent. The next mail says: lunch at noon for you. All its words speak against spam. One percent. And now it gets exciting: free lunch! One word says spam, the other says the opposite, and lunch is a bit stronger. Thirty-nine percent. It stays in the mailbox. We would probably not have been sure
             either.""", bars([("free prize for you", 80, "bad", "80%"), ("free lunch", 39, "hi", "39%"), ("lunch at noon for you", 1, "ok", "1%")], w=300, top=100), "how likely it is spam"),
        step("A new mail", "Why is it called naive?",
             """This method is called naive Bayes. Bayes, because it turns a question round, as we did with the medical test. We know how often spammers write free. And we want to know how likely it is spam when it says free. And naive, because it treats all words as if they had nothing to do with each other. That is wrong, of course! After cheap, the word pills comes more often than after lunch. The filter does not see that. It throws all words into a bag, and shakes it. The amazing thing is that it works
             anyway. We do not need the exact chance, we only need to be on the right side.""", flow(("free prize for you", None), ("a bag of words", "hi"), ("each one votes alone", "ok"), box_w=190), "the order of the words is lost"),
        step("A word that was never seen", "A word that was never seen",
             """There is a small trap. The word prize never appeared in a good mail. So is a good mail with this word impossible? If we took that seriously, a single word would decide everything. Your aunt writes about the prize in her garden contest, and her mail lands in the rubbish, whatever else she writes. So we use a trick. We act as if we had seen every word once more than we really did. Never becomes once. The word is still suspicious, but the others still have a
             say.""", bars([("seen in good mail", 0, "bad", "0 times"), ("with the trick", 1, "ok", "counted as once")], w=280, title="the word prize"), "rare is not impossible"),
        step("A larger mailbox", "It learns very fast",
             """How many mails does it need? With only ten, it is right in seventy-seven percent of the cases. With a hundred, it is eighty-five. Three thousand hardly help any more: eighty-six. So it learns extremely fast. And it can go on learning for ever. If you click on spam, a few counters go up by one, and that is all. It has one weakness, though: it is too sure of itself. If a mail says win now three times, it counts that as three separate proofs, and claims ninety-nine point nine nine
             percent.""", dict(type="chart", x=(0, 4), y=(70, 90), xticks=[(1, "10"), (2, "100"), (3.5, "3,000")], xlabel="mails to learn from", ylabel="right, in percent", lines=[([(1, 77), (2, 85), (3.5, 86)], "ok")], points=[(1, 77, "ok"), (2, 85, "ok"), (3.5, 86, "ok")]), "a hundred mails are nearly enough"),
        step("A new mail", "What to remember",
             """To sum up. Count how often each word appears in spam, and how often in good mail. That gives each word a weight. For a new mail, add up the weights of its words. Count every word once more than you have seen it, so that nothing is impossible. The method is naive, because it forgets the order of the words. But it learns quickly, needs few examples, and is hard to beat for simple texts. Just do not believe it when it says that it is one hundred percent sure.""",
             flow("count words", ("a weight for each", "hi"), ("add them up", "ok")), "count, weigh, add"),
    ]
