"""The story of a cookbook that understands wishes."""

from course import bars, flow, step

TITLE = "Embedding Search"
SUBTITLE = "Somebody wants seafood, and the cookbook only knows a trout. A map of meanings brings the two together, with one call and a little arithmetic."
ABOUT = """
An ordinary search compares letters. An embedding search compares meanings. A small model turns each text into a list of numbers, a place on a map, and similar things lie close together.

This is the basis for everything in this chapter. Here it is written in plain Java: one call to the model, and one formula. The project also shows what such a map does not understand.
"""
WORDS = [("embedding", "a place on the map of meanings, as a list of numbers"), ("vector", "another word for such a list of numbers"), ("cosine similarity", "how much two lists point in the same direction"), ("dimension", "how many numbers are in the list, here 384"), ("semantic search", "searching by meaning instead of by letters")]
CODE = ["Meaning.of", "Meaning.similarity", "Search.byMeaning"]
CASES = [("One search among n texts with d numbers each", "O(n d)", "O(n d)", "O(n d): every text is compared"), ("Calls to the model", "one for each wish", "one for each wish", "one for all texts, at the start"), ("Space", "O(n d)", "O(n d)", "O(n d): about 1.5 kilobytes for a text")]
NOTE = "The simple rival is the search for words. It is unbeatable for names and numbers, for example when somebody looks for exactly the trout."
MISTAKES = [("Mixing two models", "Each model draws a map of its own. The places of one mean nothing on the other"), ("Putting everything on the map again for each question", "Do it once, and keep it. Only the question is new"), ("Believing every hit", "There is always a nearest one, even for a bicycle"), ("Hoping that it understands not and without", "It mostly notices what a text is about. Conditions belong in ordinary code")]
USE = ["Searching in texts of people who use other words than you", "As a first step before a language model answers"]
AVOID = ["Article numbers, names and exact terms", "Strict conditions, such as allergies"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to try wishes of your own, install Ollama from ollama.com, and fetch the small model once. The download has 45 MB.", "ollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a wish or a recipe. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Why does a wish for something from India also find pancakes, when we search for words?", "Because of the word from, which is in the text about pancakes. Such small words say nothing about the meaning."), ("How many comparisons does a search among a million recipes need?", "A million, with 384 multiplications each. A later project shows how to avoid that."),
             ("How would you make sure that somebody with an allergy never gets the wrong dish?", "Not with the map. Store the ingredients as fields, and filter with ordinary Java.")]
SOURCES = ["The recipes are invented. The map of meanings comes from all-MiniLM, a small open model. All similarities are measured."]
HERO = 2


def steps():
    return [
        step("Searching for words", "The cookbook does not understand",
             """You have a small cookbook as an app. Somebody types: seafood. And the app says, nothing found. But there is a grilled trout in it! Only, the word seafood does not appear in the recipe. The search compares letters, and it does not know that a trout lives in the water. A dessert for a birthday finds nothing either, in spite of the chocolate cake. And something spicy from India? There it finds pancakes, because they come golden from the pan. The little word from was enough. We need a search that knows what is meant.""",
             dict(type="grid", rows=[["nothing"], ["nothing"], ["pancakes"]], row_labels=["seafood", "birthday dessert", "spicy, from India"], marks={"0,0": "bad", "1,0": "bad", "2,0": "bad"}), "it compares letters, and not meanings"),
        step("A place on the map", "A map of meanings",
             """Imagine a huge map. It does not show cities, but meanings. Soup lies near stew and salad, and a bicycle is far away. Every text has its place on this map. A small model knows it. It has read very many sentences, and has learned which ones belong together. We send it a text, and it sends back the place. On a normal map, two numbers would be enough. Here, there are three hundred and eighty-four. Nobody can imagine that, but Java does not mind. For Java, it is simply an array of numbers.""",
             bars([("soup and salad", 56, "ok", "0.56"), ("soup and stew", 47, "ok", "0.47"), ("soup and bicycle", 20, "bad", "0.20")], w=280, title="how near"), "what belongs together lies close together"),
        step("A place on the map", "Do they point the same way?",
             """How do we measure whether two texts are near? Imagine that you are standing in the middle of the map, and point at both places, one with each hand. If your arms point the same way, the texts mean something similar. If they stand at a right angle, they have nothing to do with each other. This is called cosine similarity. In Java, it is a small loop. Multiply the numbers in pairs, add everything up, and divide by the lengths. One means the same direction, and zero means a stranger. You could have written that in your first week with Java.""",
             flow(("multiply in pairs", "cold"), ("add up", "hi"), ("divide by the lengths", "ok")), "one small loop"),
        step("Searching for meaning", "Seafood finds the trout",
             """Now we put it together. At the start, all eight recipes are put on the map, in a single call. That has to be done only once. When a wish comes in, only the wish needs a place. Then Java compares it with all the recipes, and sorts them. And look: seafood finds the grilled trout. The birthday gets the chocolate cake. Something spicy from India finds the vegetable curry, though the word India is not in it. And on a hot day, the iced melon comes first. Not one of these recipes contains the words of the wish.""",
             dict(type="grid", rows=[["grilled trout"], ["chocolate cake"], ["vegetable curry"], ["iced melon"]], row_labels=["seafood", "birthday dessert", "spicy, from India", "so hot today"], marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "3,0": "ok"}), "other words, and still the right dish"),
        step("What the map does not understand", "Iced melon in winter",
             """Before you fall in love with it, let us try to trip it up. Something for a freezing winter evening. The answer is: iced melon! Freezing and frozen lie close together. A person would long for a hot soup. The next one is worse. Dinner without meat brings a beef stew. The map notices that this is about meat, and overlooks the little word without. For somebody who eats no meat, that is annoying. With an allergy, it would be dangerous. So the map shows what a text is about, and not what you want or do not want.""",
             dict(type="grid", rows=[["iced melon"], ["beef stew"]], row_labels=["freezing evening", "without meat"], marks={"0,0": "bad", "1,0": "bad"}), "near does not mean suitable"),
        step("What the map does not understand", "There is always a nearest one",
             """And what happens if somebody wants to repair a bicycle? The cookbook suggests a chocolate cake. That is a nice idea, but no help. The search always finds something, because one recipe is always the nearest. Here, the number gives it away. It is only zero point zero seven, almost nothing. The trout had more than half. So look at the number as well, and say, I have nothing for that. But be careful with fixed limits. The iced melon on the hot day only had zero point two four, and it was exactly right.""",
             bars([("seafood: trout", 54, "ok", "0.54"), ("hot day: melon", 24, "ok", "0.24"), ("bicycle: cake", 7, "bad", "0.07")], w=280, title="how near"), "the nearest one may still be far away"),
        step("Searching for meaning", "What to remember",
             """To sum up. A small model gives every text a place on a map of meanings. What means something similar lies close together. Java compares the directions with one short loop. Put your texts on the map once, and then only each new question. So people find what they mean, even with other words. But the map does not understand, without, and not, and there is always a nearest one. For names, for numbers and for strict conditions, use ordinary code. Together, they are strong. And that is exactly what we do next, with a library.""",
             flow(("a wish", "cold"), ("a place on the map", "hi"), ("the nearest texts", "ok")), "compare meanings, not letters"),
    ]
