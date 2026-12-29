"""The story of letters that have to go into the right drawer."""

from course import bars, flow, step

TITLE = "Naive Bayes with scikit-learn"
SUBTITLE = "Bill, delivery or password? Each letter to a company finds its drawer, after only a few examples."
ABOUT = """
A company gets hundreds of letters a day, and each one has to go to the right people. Counting words and naive Bayes do this in two lines of code, with chances for each drawer.

The project also compares the method with a stronger rival. With plenty of examples there is hardly any difference. With ten examples, the naive one is far ahead.
"""
WORDS = [("bag of words", "a text as counts of its words; the order is forgotten"), ("vectorizer", "turns texts into a table: one column for each word"), ("sparse", "a table that is mostly zeros, stored without them"), ("tf-idf", "words that appear in almost every text get a small weight"), ("bigram", "a pair of words that stand next to each other")]
CODE = ["sorter", "rival", "strongest", "letters"]
CASES = [("Time to learn", "O(words in all letters)", "the same", "the same"), ("Time for one answer", "O(words in the letter)", "the same", "times the number of drawers"), ("Space", "O(different words · drawers)", "the same", "with pairs of words: many times more")]
MISTAKES = [("Building the word list from all letters, the exam included", "Put the vectorizer into the pipeline, so that it only sees the letters to learn from"), ("Adding more and more tricks", "Weighing words and counting pairs changed almost nothing here. Measure first."), ("Turning the table into a normal one with all its zeros", "It can become too large for the memory")]
USE = ["Sorting short texts into a few drawers", "Few examples, or a quick first answer"]
AVOID = ["Irony, longer arguments, and anything where the order decides"]
EXERCISES = [("Which drawer gets a letter with only unknown words?", "The one that is most common: only the prior is left."), ("Why is 100% impossible here?", "In some letters, both sentences pull in different directions."), ("Write a letter that fools it.", "For example: my password for the invoice of the parcel. It has words from all three drawers.")]
SOURCES = ["Ng and Jordan, *On Discriminative vs. Generative Classifiers*, 2002, explains why naive Bayes is ahead with few examples.", "The letters are made up."]
HERO = 1


def steps():
    return [
        step("Letters and drawers", "Three drawers",
             """You work in the post room of a company. Every letter has to go into one of three drawers. Bill, for those who complain about money. Delivery, for those who wait for a parcel. And password, for those who cannot log in. People write what they like: hello, please help, the driver did not ring, best wishes. In between, there is always the part that matters. And sometimes one letter speaks of two things at once. After three hundred letters, you know the work. Could a program learn it from
             them?""", flow(("driver did not ring", None), ("which drawer?", "hi"), ("delivery", "ok"), box_w=190), "somewhere in the letter is the part that matters"),
        step("Words become columns", "Texts become a table",
             """A model wants numbers in a table. So how does a letter become a row? We make one column for each word that appears anywhere. That gives eighty-two columns. In each row we count how often each word comes in this letter. Most words do not appear, so eighty-five percent of the table is zero. The library stores only what is not zero, and that saves a lot of memory. Such a row is called a bag of words. We know what is inside, but the order is gone.""",
             dict(type="grid", rows=[["1", "0", "1", "0", "1"], ["0", "0", "1", "0", "2"], ["0", "1", "0", "1", "0"]], col_labels=["driver", "log", "hello", "in", "parcel"], row_labels=["a letter", "another", "one more"], cell_w=78, marks={"0,0": "hi", "0,2": "hi", "0,4": "hi", "1,2": "hi", "1,4": "hi", "2,1": "hi", "2,3": "hi"}), "a row for each letter, a column for each word"),
        step("The drawers", "Ninety-five of a hundred",
             """The program learns from the three hundred letters, and then sorts two thousand new ones. Ninety-five of a hundred go into the right drawer. Whoever guesses blindly gets thirty-three. And we can ask it what it has looked at. For the bill, the strongest words are payment, invoice and amount. For the password, they are cannot, log in, and password itself. That makes sense. If there were strange words in this list, such as the name of one single customer, we should be
             worried.""", bars([("guessing", 33, None, "33%"), ("naive Bayes", 95, "ok", "95%")], w=330, top=100), "2,000 new letters"),
        step("One letter", "A letter that is not clear",
             """Here is a difficult one. Hello, the parcel never came, and I want a refund. Which drawer? Parcel belongs to the delivery, and refund belongs to the bill. The program says: delivery with forty-seven percent, bill with forty-one, and password with twelve. That is a good answer, because it is honest. In real life, you would build it like this. If the program is sure, the letter goes straight into the drawer. If it is not, a person looks at it. So the easy letters are quick, and nobody gets angry about the hard
             ones.""", bars([("delivery", 47, "ok", "47%"), ("bill", 41, "hi", "41%"), ("password", 12, None, "12%")], w=320, top=100), "not sure: a person should look at it"),
        step("With very few examples", "Ahead with few examples",
             """Is there something better? We let logistic regression compete, which you know already. With three hundred letters, it is a tiny bit better: ninety-five point one, against ninety-four point six. But let us take only ten letters to learn from. Then naive Bayes gets seventy percent, and its rival only fifty-two. Why? The naive one makes a strong and simple assumption about the world. It is a bit wrong, but it saves a lot of learning. With few examples, a simple idea is better than a free mind. With many examples, it
             turns round.""", bars([("naive Bayes, 10 letters", 70, "ok", "70%"), ("its rival, 10 letters", 52, "bad", "52%"), ("naive Bayes, 100 letters", 94, "ok", "94%"), ("its rival, 100 letters", 95, "ok", "95%")], w=260, top=100), "few examples: the simple idea wins"),
        step("The drawers", "What to remember",
             """To sum up. A text becomes a row of numbers when you count its words. Naive Bayes learns from that in a moment, and sorts letters with astonishing success. Look at the strongest words, to see whether it has learned something sensible. Let people look at the letters where it is not sure. With few examples, the simple method is ahead, and with many, others catch up. Before you call a giant language model to sort your mail, try these two lines
             first.""", flow(("count the words", "cold"), ("naive Bayes", "hi"), ("the right drawer", "ok"), box_w=170), "small, quick, and good enough for many tasks"),
    ]
