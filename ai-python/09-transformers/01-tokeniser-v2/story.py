"""The story of a pair of scissors that knows every language."""

from course import bars, flow, step

TITLE = "Tokeniser with a Library"
SUBTITLE = "The same scissors and glue, but fast, and for every language and every emoji. Nothing is unknown any more."
ABOUT = """
The library does exactly what we did by hand, only much faster. And it has a clever trick: it does not begin with letters, but with bytes, the smallest parts that every text in a computer is made of.

So there is nothing that it cannot cut. The price for that is not the same for everybody, though, and this project shows why.
"""
WORDS = [("byte", "a number from 0 to 255; all text in a computer consists of them"), ("byte-level", "begins with bytes, so nothing is unknown"), ("special token", "a sign for the start, the end, or for filling up"), ("padding", "filling up short texts, so that all are equally long"), ("attention mask", "says what is real text, and what is only filling")]
CODE = ["train", "with_frame", "shown", "handful"]
CASES = [("Time to cut n letters", "O(n)", "O(n log n)", "O(n log n)"), ("Pieces for a word", "1", "1 to 3", "one for each byte, in a foreign script"), ("Space for m pieces", "O(m)", "O(m)", "O(m)")]
MISTAKES = [("Another tokeniser than in training", "The numbers then mean something else, and the model talks nonsense. Always keep both together."), ("Forgetting the mask", "Then the network also reads the filling"), ("Counting words to guess the price", "Count pieces. In other languages, there may be several times as many.")]
USE = ["Always, for real texts"]
AVOID = ["Nothing speaks against it. Only if you want to understand it, build it by hand once."]
EXERCISES = [("Why does an emoji need up to four pieces?", "It consists of four bytes, and they were never glued together, because it did not occur in training."), ("How would you make German cheaper here?", "Put German texts into the training of the tokeniser."), ("A text has 3 real pieces, and the longest one has 7. How many fillings are needed?", "4.")]
SOURCES = ["Radford and others, *Language Models are Unsupervised Multitask Learners*, 2019, for the bytes; Petrov and others, *Language Model Tokenizers Introduce Unfairness Between Languages*, 2023."]
HERO = 2


def steps():
    return [
        step("A small book", "A whole book",
             """By hand, we cut up a few lines about bakers. Now we take a small book with two thousand sentences: the doctor discovered the bread without any help, and more like that. Our own program would be slow here, because it counts everything anew after each rule. The library does the same work in a moment. It counts pairs, glues the most frequent one, and counts again. You already know everything that happens inside. That is a good feeling when you use a
             library.""", flow(("2,000 sentences", "cold"), ("count and glue", "hi"), ("a list of pieces", "ok"), box_w=165), "the same work, only much faster"),
        step("How many pieces", "How long should the list be?",
             """At the beginning, there are only the smallest parts, and each sentence has about fifty-five pieces. With three hundred on the list, it is thirty-one. With four hundred, not even fifteen. We allow up to six hundred, but the machine stops at four hundred and thirty-five. Why? There is nothing left to glue! Every word in the book is now one single piece. In a real library full of books, that never happens. There are always more rare words, and you have to decide yourself when to
             stop.""", bars([("259 pieces", 54.9, "bad", "54.9"), ("300", 31.1, "hi", "31.1"), ("400", 14.5, "ok", "14.5"), ("435", 10, "ok", "10.0")], w=300, title="pieces for each sentence"), "until there is nothing left to glue"),
        step("Nothing is unknown", "Nothing is unknown",
             """Do you remember the zebra? By hand, a letter that we had never seen became a question mark. Here comes the trick. In a computer, every text consists of bytes, and there are only two hundred and fifty-six of them. If we begin with those in place of letters, we can cut everything. The German word for cheese, Japanese, a smiling face: everything goes in, and comes out again unchanged. The machine has never seen a smiling face. It simply takes its four
             bytes.""", dict(type="grid", rows=[["Käse", "5 pieces"], ["日本", "6 pieces"], ["🙂", "4 pieces"]], cell_w=130, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "everything consists of bytes"),
        step("A fair price", "Is that fair?",
             """But not everybody pays the same. The baker baked the bread takes seven pieces in English. The same sentence in German takes twenty! The machine has only read an English book, so it has no pieces for German words. It has to put them together from crumbs. That is more than a detail. Many services charge for each piece, and more pieces also mean more waiting. So people whose language was rare in training pay more for the same sentence. Whoever builds a list of pieces also decides about
             fairness.""", bars([("in English", 7, "ok", "7"), ("in German", 20, "bad", "20")], w=300, title="pieces for the same sentence"), "the same sentence, almost three times the price"),
        step("Ready for a network", "Ready for a network",
             """Two small things are still missing. A network has to know where a text begins, and where it ends. So there are special signs for that, which never occur in normal text. And it wants to read many texts at the same time. But one has ten pieces, and the other has eleven. So the shorter one is filled up with a sign that means nothing. A second list says what is real and what is only filling. Otherwise, the network would try to find a meaning in the empty
             places.""", dict(type="grid", rows=[["start", "text", "text", "end", "filling"], ["real", "real", "real", "real", "not real"]], cell_w=92, marks={"0,0": "hi", "0,3": "hi", "0,4": "dim", "1,4": "bad"}), "a frame, and filling for short texts"),
        step("Cut it", "What to remember",
             """To sum up. In real life, you let a library cut your text. It counts and glues, just as you did by hand. It begins with bytes, and therefore it can cut every language and every emoji. Special signs mark the start and the end, and short texts are filled up. Always keep the pieces and the model together, because the numbers only make sense in this pair. And remember that rare languages pay more. Now we have numbers. How do they get a meaning? The words have to look at each
             other.""", flow(("text", "cold"), ("pieces", "hi"), ("numbers with a frame", "ok"), box_w=160), "every text, in every language"),
    ]
