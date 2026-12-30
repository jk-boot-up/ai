"""The story of a phone that guesses the next word."""

from course import bars, flow, step
from phone import Phone

TITLE = "N-Gram Language Model"
SUBTITLE = "A phone guesses your next word, although it only counts. It is the great-grandfather of all language models."
ABOUT = """
Above the keyboard of your phone, there are three words. How does it know what you are going to write? It has counted which word usually comes next.

This small idea is already a real language model. The largest ones of today are still trained for the same task: guess the next word. Only they no longer count.
"""
WORDS = [("language model", "says how likely each next word is"), ("n-gram", "n words in a row"), ("smoothing", "unknown things get a small chance, too"), ("backing off", "if the long memory knows nothing, ask a shorter one"), ("perplexity", "between how many words the model wavers on average"), ("temperature", "how much courage it has while writing")]
CODE = ["Phone"]
CASES = [("Time to learn n words, memory k", "O(n · k)", "O(n · k)", "O(n · k)"), ("Time for one suggestion", "O(words seen here)", "O(vocabulary)", "O(vocabulary)"), ("Space", "O(n · k)", "O(n · k)", "grows with every new combination")]
MISTAKES = [("What was never seen gets the chance zero", "Then one new word makes a whole sentence impossible. Always mix in a small chance."), ("As long a memory as possible", "Then it knows the old messages by heart, and is helpless with new ones"), ("Believing that it understands", "It only counts. It says the same after \"early\" and after \"late\".")]
USE = ["Suggestions on small devices", "As a simple comparison for every other language model"]
AVOID = ["When something from the beginning of the sentence matters"]
EXERCISES = [("\"the\" was followed by bus 5 times, and by 10 other words in all. How likely is bus, if you only count?", "5 / 13 with the numbers of the demo: 38%."), ("A model wavers between 4 words. How many tries does it take on average to find the right one?", "At most about 4, and usually fewer."), ("What does it write with very little courage?", "Always the most likely word, so always the same.")]
SOURCES = ["Shannon, *A Mathematical Theory of Communication*, 1948; Witten and Bell, 1991, for mixing in the shorter memory."]
HERO = 1


def suggest(text):
    return bars([(w, round(p * 100), "ok" if i == 0 else None, f"{p:.0%}") for i, (w, p) in enumerate(Phone(3).suggest(text))], w=240, top=100, title=text + " ...")


def steps():
    return [
        step("Count what comes next", "Three words above the keyboard",
             """You take your phone and write: I am. Above the keyboard, three words already appear: at, on, late. How does it know that? It cannot read your thoughts. It has only looked at your old messages, and it has counted. Here, there are thirty-six short ones. After the word the, bus came five times, station three times, cinema three times, train once and pizza once. That is all the phone knows. It is a very simple list: what came after what, and how
             often.""", bars([("bus", 5, "ok", "5"), ("station", 3, None, "3"), ("cinema", 3, None, "3"), ("train", 1, "dim", "1"), ("pizza", 1, "dim", "1")], w=260, title="after \"the\""), "count what came after what"),
        step("The words above the keyboard", "Look two words back",
             """If you only look at the last word, it is not very exact. So the phone looks at the last two. After I am, there is at, on, or late. After do you want, it says to, with ninety-five percent! It has never seen anything else there. And if you have not written anything yet, it suggests I, see and we, because most messages begin like that. It sounds clever, but nothing in it has understood anything. It is only a very good
             memory.""", dict(type="group", items=[suggest("i am"), suggest("see you"), suggest("do you want")]), "the last two words decide"),
        step("Never seen before", "What it has never seen",
             """What if you write something new? After at the, pizza has never come so far. If you only count, that would be impossible, with a chance of zero. But you may well want to write: at the pizza place. So nothing may ever be completely impossible. The phone then asks a shorter memory: how often does pizza come after the? And how often at all? It mixes these answers in. So pizza gets two percent. That is not much, but it is not zero. This little bit of doubt is very
             important.""", bars([("cinema, seen once", 22, "ok", "22%"), ("pizza, never seen", 2, "hi", "2%")], w=280, top=100, title="after \"at the\""), "nothing is ever completely impossible"),
        step("How long a memory", "How far back should it look?",
             """Would it be better to look four words back? We measure between how many words the phone wavers. Without any memory, it is about thirty. With one word, five. With two, four on new messages. With four words, it is five again! It has learned the old messages by heart, for there it is better than ever. But with new ones, it finds nothing that fits. You know this from everywhere in this course: whoever learns by heart fails with something new. With so few messages, two words back is
             best.""", dict(type="chart", x=(-.3, 4.3), y=(0, 7), xlabel="words back", ylabel="wavers between", xticks=[(1, "1"), (2, "2"), (4, "4")], lines=[([(1, 4.0), (2, 2.3), (4, 1.8)], "cold", "known messages"), ([(1, 4.9), (2, 4.1), (4, 5.0)], "ok", "new messages")]), "low is good, and two words back is best"),
        step("The phone writes by itself", "Let it write by itself",
             """Now for the fun part. We always take a word that the phone suggests, and put it at the end. Then we ask again. So the phone writes whole messages alone! With little courage, it takes the most likely words: I am at home. It is right, but a little boring. With more courage, it is more colourful: I will be home soon. With far too much, nonsense comes out. Every chat program works in just this way: guess a word, put it at the end, and guess again. And there, too, is a small wheel for the
             courage.""", dict(type="grid", rows=[["i am at home"], ["i will be home soon"], ["i be at i are and home we"]], row_labels=["little courage", "normal", "far too much"], cell_w=280, marks={"0,0": "ok", "1,0": "ok", "2,0": "bad"}), "guess a word, put it at the end, guess again"),
        step("It does not understand", "It does not understand",
             """But do not be fooled. We write: the bus is late, so I am. You would expect: angry, or late as well. The phone suggests: at. And if the bus is early, it says exactly the same. It only looks at the last two words, and there is I am in both cases. What happened earlier in the sentence is gone. For real language, that is far too little, for sentences have a thread that runs from the beginning to the end. So we need a better memory. That is what comes
             next.""", dict(type="grid", rows=[["the bus is late so", "i am", "at"], ["the bus is early so", "i am", "at"]], cell_w=180, marks={"0,0": "dim", "1,0": "dim", "0,1": "ok", "1,1": "ok", "0,2": "bad", "1,2": "bad"}), "it only sees the last two words"),
        step("Count what comes next", "What to remember",
             """To sum up. A language model says how likely each next word is. The simplest one only counts what came after the last words. If it knows nothing, it asks a shorter memory, and nothing is ever impossible. A longer memory is not always better, because then it learns by heart. If you let it guess again and again, it writes by itself. It does not understand anything. And yet, this very task, guessing the next word, has become the key to the most powerful machines of our
             time.""", flow(("the last words", "cold"), ("what came next?", "hi"), ("guess", "ok"), back="put it at the end", box_w=150), "guess the next word, again and again"),
    ]
