"""The story of a cookbook that teaches a tiny model to write."""

from course import bars, flow, step

TITLE = "The Next Word in Java"
SUBTITLE = "A language model guesses the next word, again and again. A tiny one, made of nothing but counting, shows what that means."
ABOUT = """
Every chat assistant does one thing: it guesses the next word, writes it down, and guesses again. Everything else grows out of that.

Here is the smallest model that does it. It reads a hundred and fifty sentences from a cookbook, counts which word followed which, and then writes recipes of its own. Its mistakes explain a lot about the large ones.
"""
WORDS = [("language model", "a program that says how likely each next word is"), ("context", "the words that the model looks back at"), ("temperature, here called warmth", "how daring the choice is: cold takes the favourite, warm also takes others"), ("training text", "what the model has read"), ("test text", "sentences that it has never seen, to find out what it really knows")]
CODE = ["NextWord.read", "NextWord.next", "NextWord.choose"]
CASES = [("Time to read n words", "O(n)", "O(n)", "O(n)"), ("Time to guess, c choices", "O(1), if one word is possible", "O(c log c)", "O(c log c), and nothing to say if the words are new"), ("Space", "O(different words)", "grows with every word it looks back", "one entry for each place in the text"), ("First guess right on new sentences", "71%, two words back", "65%, one word back", "9%, without looking back")]
NOTE = "The simple rival always says the most common word. It looks back at nothing, and is right in nine percent of the places."
MISTAKES = [("Testing with the sentences that it has read", "It knows them by heart. Keep some aside that it never sees"), ("Always taking the most likely word", "The text goes round in circles. Allow a little chance"), ("Making the memory longer and longer", "New sentences then no longer match anything. Networks solve that, because they also know similar words")]
USE = ["To understand what a language model does", "Suggestions while typing, in a small and closed field"]
AVOID = ["Everything where the sense of a sentence matters"]
EXERCISES = [("Which word always follows \"wooden\" in this cookbook?", "Spoon, in one hundred percent of the cases. It has never seen anything else."), ("Why does the model that looks back four words sometimes have no idea?", "It has never read exactly these four words in this order. For it, similar is not enough."), ("Read all two hundred sentences, and test with the last fifty again. What do you expect?", "Far better numbers, and they are worthless: the model has seen the answers.")]
SOURCES = ["The sentences are invented and put together by chance. The idea of counting the next word: Claude Shannon, 1948."]
HERO = 1


def steps():
    return [
        step("The cookbook", "Can you finish the sentence?",
             """Take the cake out of the. What comes next? Oven, of course. You did not have to think about it. You have heard so many sentences that you simply know how they go on. And exactly this is what the famous chat assistants do. They guess the next word, write it down, and guess the next one again. Nothing more! We want to see that in small. Our model reads a hundred and fifty short sentences from a cookbook. Fifty more are put aside. It never gets to see those, because we need them later for an honest test.""",
             flow(("take", "cold"), ("the", "cold"), ("cake", "cold"), ("out of the", "cold"), ("oven?", "hi")), "what comes next?"),
        step("Counting", "Nothing but counting",
             """How does it learn? It counts. For every word in the book, it notes which word came next. After the word wooden, there was always a spoon. So it is completely sure: one hundred percent. After the word into, three words are possible. Big, with thirty-seven percent, then thin, then small. And after the word the, almost everything can follow, stew or cake or oven, each with a few percent. That is already a language model. A list of chances for the next word. In Java, it is one map inside another map.""",
             bars([("big", 37, "ok", "37%"), ("thin", 33, "hi", "33%"), ("small", 30, "hi", "30%")], w=300, title="after \"into\""), "chances for the next word"),
        step("Writing", "The model starts to write",
             """Now it may write. The easiest way is to always take the most likely word. Listen to this. Stir the stew with a big spoon, and add a big spoon, and add a big spoon, and add a big spoon. It never gets out of there! The favourite leads to the next favourite, and round it goes. So we give chance a little room, and let it also take the second or third best word. Then we get: serve the apples into thin pieces. No longer a circle, but not really sense either. It only looks back at one single word.""",
             flow(("a", "hi"), ("big", "hi"), ("spoon", "hi"), ("and add", "hi"), back="and again, and again"), "always the favourite: round in circles"),
        step("Looking further back", "A longer memory",
             """What if it looks back further? With one word, it writes: take the oven until it rest for two minutes. With two words: take the omelette out of the oven, and let it rest for five minutes. That sounds almost right. Only, nobody bakes an omelette in the oven here. The model has forgotten what it was about. With four words, the omelette comes out of a small pan, just as it should. The longer the memory, the more sense it makes. So, simply make it longer and longer?""",
             dict(type="grid", rows=[["take the oven until it rest"], ["the omelette out of the oven"], ["the omelette out of a small pan"]], row_labels=["1 word back", "2 words back", "4 words back"], marks={"0,0": "bad", "1,0": "hi", "2,0": "ok"}), "a longer memory makes more sense"),
        step("The price of a long memory", "The price of a long memory",
             """Now we take the fifty sentences that it has never seen. In how many places is its first guess right? Without looking back, nine percent. With one word, sixty-five, and with two, seventy-one. But with four words, it falls again, and with eight, only fifty-two percent are left. Why? It has never seen exactly these eight words in this order, so it has no idea at all. It has learned the book by heart, and is helpless as soon as something is a little different. This is called overfitting, and it is the most common mistake of all.""",
             bars([("0 back", 9, "bad", "9%"), ("1 back", 65, "hi", "65%"), ("2 back", 71, "ok", "71%"), ("4 back", 64, "hi", "64%"), ("8 back", 52, "bad", "52%")], w=300, title="first guess right, new sentences"), "too little memory is bad, and too much as well"),
        step("Warm and cold", "Warm and cold",
             """There is one more knob, and you also find it on every large model. It is called temperature. Cold means careful: the favourite is taken more often. Warm means daring: all words get almost the same chance. In our example, the favourite after the word the is stew. Cold, it is taken two hundred times out of a thousand. Normal, about a hundred times. And hot, only seventy-four times. For an invoice you want it cold. For a birthday poem, a little warmer. The model itself has not changed at all. Only the choice has.""",
             bars([("cold", 204, "cold", "204"), ("normal", 104, "hi", "104"), ("hot", 74, "bad", "74")], w=300, title="takes the favourite, of 1000"), "the same model, more or less daring"),
        step("Counting", "What to remember",
             """To sum up. A language model gives every possible next word a chance. One is chosen, written down, and then it starts again. Our model learns by counting. If it always takes the favourite, it goes round in circles. A short memory makes nonsense, and a memory that is too long only knows the book by heart. The large models do the same job, but with a network instead of a list. A network knows that cake and pie are similar. That is why it can also go on with sentences that nobody has ever written.""",
             flow(("the words so far", "cold"), ("chances", "hi"), ("choose one", "ok"), back="write it down, and again"), "guess, write, and guess again"),
    ]
