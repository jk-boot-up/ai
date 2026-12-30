"""The story of a question that shares no word with its answer."""

from course import bars, flow, step

TITLE = "Embedding Search"
SUBTITLE = "Something warm for a cold evening, you say. No recipe contains these words. Still, every cook knows at once what you mean."
ABOUT = """
A search for words only finds what is written there. But people ask in their own words. A search by meaning gives each text a place on a map, and then takes whatever lies closest.

Here, you build such a search yourself, from the first sentence to the finished result. The words get their places only from the company they keep. Nothing has to be downloaded.
"""
WORDS = [("embedding", "the place of a text on the map of meanings, as a row of numbers"), ("semantic search", "searching by meaning, not by letters"), ("cosine similarity", "how much two directions agree, from zero for not at all to one for completely"), ("co-occurrence", "how often two words turn up together"), ("PMI", "whether two words meet more often than by chance")]
CODE = ["talk", "Places", "Places.of", "Places.alike", "Places.neighbours", "same_words", "Shelf", "Shelf.search"]
CASES = [("Time to learn, n sentences and w words", "O(n · w² + w³)", "the same", "the same"), ("Time to search r recipes, d numbers each", "O(r · d)", "O(r · d)", "O(r · d)"), ("Space", "O((w + r) · d)", "O((w + r) · d)", "O((w + r) · d)")]
NOTE = "The sentences are made up by the program, and each word belongs to one kind of dish. Real language is less tidy, so a real model needs far more text."
MISTAKES = [("Using two different maps", "The question and the recipes have to go through the same model. Otherwise, their places cannot be compared."), ("Working out all the places again for each question", "The places of the recipes stay the same. Save them."), ("Relying on it for names and numbers", "An article number has no meaning. There, the old search for words is better.")]
USE = ["When people ask in their own words, and do not know those of the text"]
AVOID = ["For exact names, numbers and codes, and when a small word such as without decides everything"]
EXERCISES = [("There are 18 recipes with 24 numbers each. How many multiplications does one search take?", "432."), ("Why does the word the hardly count?", "It is found in very many sentences, so it says little about the meaning."), ("What happens with a question that contains only unknown words?", "It has no place on the map. All recipes are equally far away, and the result means nothing.")]
SOURCES = ["Harris, *Distributional Structure*, 1954; Levy and Goldberg, *Neural Word Embedding as Implicit Matrix Factorization*, 2014."]
HERO = 2


def steps():
    return [
        step("A kitchen full of recipes", "Something warm for a cold evening",
             """It is raining, you come home, and you say: I would like something warm for a cold evening. Anybody in the kitchen knows what you mean. They will make you a soup. Now you put the same question to a computer. It has eighteen recipes. One of them says, lentils, carrots, leek, simmer. The word warm is not in it, and neither is evening. No one writes into a recipe that it is good for rainy days. So how is a computer supposed to know that these two belong
             together?""", flow(("warm, cold evening", "cold"), ("?", "bad"), ("lentils, carrots, leek", "cold"), box_w=165), "the same thing, in quite different words"),
        step("Searching for words", "The old way finds nothing",
             """First, we try the old way. The computer compares the words of the question with the words of each recipe, and counts how many they share. The result is zero. Not a single recipe fits. We try seventeen more questions. A treat for my birthday party. Quick, because the kids are hungry. Every time, it is zero. This is not because the computer is slow, or because recipes are missing. It simply looks at letters, and letters know nothing about hunger, or about winter. You know this from shops on the internet. You have to guess the word that the shop
             uses.""", bars([("questions with a hit", 0, "bad", "0 of 18")], w=280, top=18, title="searching for the same words"), "letters know nothing about winter"),
        step("Words get places", "Tell me who you go with",
             """So where does a meaning come from? There is an old saying: tell me who you go with, and I will tell you who you are. The same is true of words. Our computer listens to six thousand sentences about food. It counts which words turn up together more often than by chance. Warm is often near broth, and thirsty is often near garden and drink. From these numbers, each word gets a place on a map. Words with the same friends come to live close together. Warm and broth are now neighbours. Warm and ice have nothing to do with each
             other.""", dict(type="chart", x=(0, 10), y=(0, 10), r=6, xticks=[], yticks=[], points=[(2, 8, "hi", "warm"), (2.9, 7, "hi", "broth"), (1.4, 6.4, "hi", "evening"), (8, 7.6, "ok", "birthday"), (7.2, 6.6, "ok", "cake"), (6.8, 2.2, "cold", "thirsty"), (7.8, 1.4, "cold", "ice"), (5.9, 1, "cold", "drink")]), "words with the same friends live close together"),
        step("Searching by meaning", "Take whatever lies closest",
             """Now it is easy. A recipe consists of words, and so we take the middle of all their places. That is the place of the recipe. We do the same with the question. Then we look which recipes are closest. Something warm for a cold evening: lentil pot, leek broth, carrot soup. Three soups! Quick, because the kids are hungry: spaghetti and noodles. I am so thirsty: lemonade and juice. The places of the recipes only have to be worked out once. For a new question, one new place is enough, and then we
             compare.""", flow(("the question", "cold"), ("its place on the map", "hi"), ("the nearest recipes", "ok"), box_w=160), "one new place, and then compare"),
        step("How often is it right", "Eighteen out of eighteen",
             """Was that just luck? We put all eighteen questions to it. Each time, we check whether the first recipe is of the right kind. The search for the same words found nothing at all. The search by meaning gets all eighteen right. That sounds almost too good, and we have to be honest here. Our little kitchen is very tidy, because each word belongs to one kind of dish. In real life, warm can also be a coat, a person, or a colour. That is why real models have read billions of sentences, and look at the whole sentence at
             once.""", bars([("the same words", 0, "bad", "0 of 18"), ("by meaning", 18, "ok", "18 of 18")], w=280, top=18, title="right kind of dish"), "in a tidy kitchen, everything is right"),
        step("A small word is overlooked", "The trap with the small word",
             """Now a trap. We ask for a cake with chocolate, and get the chocolate cake. Very good. Then we ask for a cake without chocolate. And we get the chocolate cake again! Why? Without is a word that our computer has never met, so it leaves it out. What remains is cake and chocolate. Large models know the word, but even they often stumble here, because the two sentences are about almost the same thing. For somebody with an allergy, that would be dangerous. So a search by meaning tells you what something is about, but not whether you want it or
             not.""", dict(type="grid", rows=[["chocolate cake", "right"], ["chocolate cake", "wrong"]], row_labels=["with chocolate", "without chocolate"], col_labels=["first result", ""], cell_w=130, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad"}), "it knows the topic, not the wish"),
        step("Words get places", "What to remember",
             """To sum up. People ask in their own words, and a search for letters then finds nothing. Words get their meaning from the company they keep. Those with the same friends live close together on the map. A text gets a place, too, and searching only means taking whatever is closest. But be careful with small words such as without, and with names and numbers. We have built all this by hand, for eighteen recipes. The next step is a finished model that has read far more than we could ever tell
             it.""", flow(("a text", "cold"), ("a place", "hi"), ("the neighbours", "ok"), box_w=140), "close together means similar"),
    ]
