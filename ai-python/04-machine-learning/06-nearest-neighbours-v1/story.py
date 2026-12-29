"""The story of a strange fruit at a foreign market."""

from course import bars, step
from demo import KINDS, market

TITLE = "Nearest Neighbours"
SUBTITLE = "Which fruit is this? Ask the five known fruits that are most like it."
ABOUT = """
This is the simplest idea in all of machine learning: things that are alike belong together. To name something new, find the most similar examples that you already know, and let them vote.

There is no learning at all. The examples are the model. That makes it easy to understand and easy to extend, and it moves all the work to the moment when a question is asked. Searching by meaning, which today's AI systems use all the time, is the very same idea with better numbers.
"""
WORDS = [("k", "how many neighbours are asked"), ("neighbour", "a known example that is close to the new one"), ("distance", "how different two examples are, as one number"), ("scaling", "bringing all columns to the same range, so that each has a say"), ("lazy learning", "nothing happens beforehand, everything when a question comes")]
CODE = ["nearest", "guess", "Scale"]
CASES = [("Time to learn, n examples", "O(1)", "O(1)", "O(1): only store them"), ("Time for one answer, c columns", "O(n · c)", "O(n · c)", "O(n · c)"), ("Space", "O(n · c)", "O(n · c)", "O(n · c): all examples are kept for ever"), ("Quality", "alike really means the same kind", "a few kinds overlap", "useless columns drown the useful ones")]
MISTAKES = [("Mixing grams and points from 0 to 10 without scaling", "The column with the largest numbers decides alone. Bring all to one range."), ("Asking only one neighbour", "One odd fruit is enough for a wrong answer. Ask several."), ("Asking nearly everybody", "Then the most common kind always wins"), ("An even number of neighbours with two kinds", "The vote can end in a draw. Decide beforehand what happens then.")]
USE = ["Few examples, and a clear idea of what alike means", "Kinds that change often: just add or remove examples"]
AVOID = ["Millions of examples and answers needed at once, without a clever index", "Hundreds of columns that mostly say nothing"]
EXERCISES = [("How would you guess a price in place of a name?", "Take the average price of the nearest examples."), ("A new kind of fruit arrives. What has to be trained again?", "Nothing. Add some examples, and it works at once."), ("The strange fruit was called a peach by three to two. What would you say to the buyer?", "Probably a peach, but not surely: 60% of the votes.")]
SOURCES = ["Fix and Hodges, 1951; Cover and Hart, *Nearest Neighbor Pattern Classification*, 1967.", "The market is made up."]
HERO = 1
MARKS = {"lemon": "hi", "peach": "bad", "mango": "ok"}
KNOWN = market(90, 1)


def chart(extra=(), segments=(), dim=False):
    names = [(KINDS[k][0][0], {"lemon": .6, "peach": 9.7, "mango": 4.4}[k], k, MARKS[k]) for k in KINDS]
    return dict(type="chart", x=(40, 320), y=(0, 10.4), xlabel="grams", ylabel="sweetness", segments=list(segments), r=4, points=[*((*i.fruit, MARKS[i.name]) for i in KNOWN), *extra], labels=names)


def steps():
    near = [(184, 7.3), (188, 7.4), (179, 7.6), (172, 7.6), (190, 7.4)]
    return [
        step("Ninety known fruits", "A strange fruit",
             """You are at a market in a foreign country. Somebody puts a fruit into your hand, and you do not know what it is. It weighs one hundred and seventy-eight grams, and it is quite sweet. What do you do? You compare it with fruits that you know. You know lemons: small, and sour. You know peaches: middle sized, and sweet. And you know mangoes: larger, and also sweet. Imagine a sheet of paper. To the right goes the weight, and upwards goes the sweetness. Each known fruit is a dot, and each kind forms
             its own little cloud.""", chart(), "ninety fruits, three clouds"),
        step("A strange fruit: 178 grams, sweetness 7.2", "Ask the neighbours",
             """Now put the strange fruit on this map, too. Who lives next door? We measure the distance to every known fruit, and take the five nearest. They are a mango of one hundred and eighty-four grams, another mango, and then three peaches. So they vote. Three say peach, two say mango. It is probably a peach. That is the whole method! It is called nearest neighbours. There is no training and no formula to learn. Tell me who your neighbours are, and I will tell you who you
             are.""", chart([(178, 7.2, "new", "?")], [(178, 7.2, *p, "new") for p in near]), "three peaches, two mangoes"),
        step("Grams drown the sweetness", "Grams shout, sweetness whispers",
             """But there is a trap. The weight goes up to three hundred, and the sweetness only up to ten. If two fruits differ by twenty grams, that is a distance of twenty. If one is as sour as a lemon and the other as sweet as a mango, that is a distance of only five. So the grams shout, and nobody hears the sweetness. The answers are right in seventy-six percent of the cases. Now we bring both to the same range, from zero to one. The smallest value becomes zero, the largest becomes one. Suddenly eighty-four percent are
             right.""", bars([("as it is", 76, "bad", "76%"), ("on one scale", 84, "ok", "84%")], w=330, top=100), "both get the same say"),
        step("How many neighbours to ask", "How many should you ask?",
             """Why five neighbours, and not one? If you ask only one, a single odd fruit can mislead you: a very light mango, for example. If you ask five or fifteen, one odd fruit does not matter any more. But do not ask too many. If you ask almost everybody, people from the other end of town vote as well, who have nothing in common with your fruit. In our market, fifteen to forty-five neighbours are best, with eighty-six percent. How do you find the right number? Try several, on fruits that are not in the
             exam.""", bars([("1 neighbour", 83, None, "83%"), ("5", 84, None, "84%"), ("15", 86, "ok", "86%"), ("45", 86, "ok", "86%"), ("89", 83, None, "83%")], w=320, top=100), "not too few, and not too many"),
        step("No learning, but slow answers", "Lazy, and that has a price",
             """This method is lazy. It learns nothing, it only collects. That has a nice side. If a new kind of fruit comes to the market, you add a few examples, and you are done. But every question means work. With a hundred known fruits, you measure a hundred distances. With a million, you measure a million, for every single question. Other models work hard once, while they learn, and answer quickly afterwards. Here it is the other way round.""",
             bars([("100 fruits", 2, "ok", "100 distances"), ("10,000 fruits", 4, "hi", "10,000"), ("1,000,000 fruits", 6, "bad", "1,000,000")], w=300), "the work for one single question"),
        step("A strange fruit: 178 grams, sweetness 7.2", "What to remember",
             """To sum up. Things that are alike belong together. To name something new, find the nearest known examples, and let them vote. Bring all columns to the same range first, or the one with the large numbers shouts down the others. Ask several neighbours, but not everybody. There is nothing to train, but every answer means looking through all examples. Keep this idea in mind. When a modern system searches texts by their meaning, it does nothing else. It looks for the nearest
             neighbours.""", chart([(178, 7.2, "new", "?")], [(178, 7.2, *p, "new") for p in near]), "tell me who your neighbours are"),
    ]
