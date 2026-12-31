"""The cookbook again, with a store from LangChain4j."""

from course import bars, flow, step

TITLE = "Embedding Search with LangChain4j"
SUBTITLE = "The cookbook gets a store for its map. Now a wish can have real conditions, and nobody gets beef who asked for a dinner without meat."
ABOUT = """
By hand, the search was a loop over a list. LangChain4j has a ready part for that, an embedding store. It keeps the texts, their places on the map, and facts about each of them.

The facts are what makes it really useful. Meaning is a feeling, and conditions are strict. Together, they repair the biggest weakness of the search by meaning.
"""
WORDS = [("embedding store", "keeps texts together with their places on the map"), ("text segment", "a piece of text, with facts about it"), ("metadata", "facts about a text, such as the time or the author"), ("filter", "a strict condition on those facts"), ("score", "how well a hit fits, from 0 to 1")]
CODE = ["Cookbook.of", "Cookbook.find", "Cookbook.readyIn"]
CASES = [("One search among n texts", "O(n)", "O(n)", "O(n): this store compares with every text"), ("Space", "O(n)", "O(n)", "O(n), in memory and in the file"), ("Conditions", "always kept", "always kept", "nothing is left, if they are too strict")]
NOTE = "The simple rival is the loop from the plain Java form. The library adds filters and saving. For more than some ten thousand texts, you would use a real database, behind the same interface."
MISTAKES = [("Writing conditions into the wish", "The map overhears the word without. Make a filter out of it"), ("Comparing the numbers of two libraries", "This one counts from zero to one, where a half means nothing in common. By hand, that was zero"), ("Filtering afterwards", "If you fetch the two best ones first and filter then, nothing may be left. The store filters before it chooses")]
USE = ["Searches with facts: price, time, date, rights", "As long as everything fits into memory"]
AVOID = ["Millions of texts: use a database for that"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to try wishes of your own, install Ollama from ollama.com, and fetch the small model once. The download has 45 MB.", "ollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a wish or a recipe. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Combine both conditions: without meat, and ready in half an hour. What is the best dish?", "Filters can be joined with and. Use LIVE=1 only if your wish is new; the filter itself needs no model."), ("Who sets the fact that there is meat in a dish?", "Somebody has to do it, once for each recipe. A language model can suggest it, but for allergies, a person should check."),
             ("Why is the score of the bicycle 0.54, and not almost zero, as by hand?", "The library adds one and divides by two. So 0.07 becomes about 0.54.")]
SOURCES = ["LangChain4j, docs.langchain4j.dev. The recipes are invented. The map of meanings comes from all-MiniLM. All scores are measured."]
HERO = 1


def steps():
    return [
        step("The same wishes", "A shelf for the map",
             """Our cookbook already understands wishes. Seafood finds the trout. We wrote that by hand, with a loop and a formula. Now we take a ready part from a library. It is called an embedding store. Think of a shelf. On it stand all the recipes, each one with its place on the map of meanings. You bring a wish, and get back the nearest ones. The results are the same as before: the curry for India, the cake for the birthday. So far, we have only saved some typing. But the shelf can do something that our loop could not.""",
             flow(("a wish", "cold"), ("the store", "hi"), ("the nearest recipes", "ok")), "the same search, with a ready part"),
        step("Wishes with a condition", "A note on every recipe",
             """We stick a small note on each recipe. How many minutes does it take? Is there meat in it? These are facts, and nothing that has to be felt. A wish can now have a condition. Something spicy from India finds the vegetable curry, which takes thirty-five minutes. But if it has to be ready in half an hour, the curry is out. No matter how well it fits! Then the tomato salad comes first. That is not very Indian, but it is on the table in ten minutes. The store first looks at the notes, and only then at the map.""",
             dict(type="grid", rows=[["vegetable curry", "35 minutes"], ["tomato salad", "10 minutes"]], row_labels=["no hurry", "in half an hour"], marks={"0,0": "ok", "1,0": "hi"}), "facts are strict, meaning is a feeling"),
        step("Wishes with a condition", "Without really means without",
             """Do you remember the embarrassing moment? Dinner without meat found a beef stew. The map hears the word meat, and overlooks the word without. No better wording helps against that, and no bigger map either. But a note does. We ask for dinner, and set the condition: meat, no. Now the lentil soup comes first, and the beef stew does not even take part. It cannot slip in, however near it is on the map. This is an important division of labour. The map suggests something, and the condition decides what is allowed.""",
             dict(type="grid", rows=[["beef stew", "grilled trout"], ["lentil soup", "tomato salad"]], row_labels=["only the wish", "with a condition"], marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "the condition decides what is allowed"),
        step("Nothing fits", "It is allowed to say nothing",
             """Somebody wants to repair a bicycle again. Without a limit, they are given a chocolate cake. So we tell the store: only show me what fits well enough. Then the bicycle gets an honest answer, namely nothing. And seafood still gets its trout. But be careful with the numbers. This library counts in a different way from our loop. Here, a half already means: nothing in common. The bicycle has zero point five four, and that sounds like quite a lot. It is not. So find your limit by trying it with your own texts, and never copy it from somewhere else.""",
             bars([("seafood: trout", 77, "ok", "0.77"), ("the limit", 60, "hi", "0.60"), ("bicycle: cake", 54, "bad", "0.54")], w=280, title="score"), "find the limit with your own texts"),
        step("Saved for tomorrow", "Saved for tomorrow",
             """Putting texts on the map costs time. With eight recipes, nobody notices. With fifty thousand, you do not want to do it again at each start. So the store can be saved in a file, with texts, places and notes. Our eight recipes need thirty-nine kilobytes. The next day, the program reads the file, and is ready at once. Only the wish has to be put on the map. But remember one thing. The file belongs to the model that made it. If you change the model, the map is a different one, and you have to begin again.""",
             flow(("recipes", "cold"), ("the map", "hi"), ("a file", "ok"), ("tomorrow, at once", "ok")), "do the work once, and keep it"),
        step("The same wishes", "And if there are more?",
             """How far does this shelf reach? It stands in the memory of your program, and it compares each wish with every single recipe. For some thousands of texts, that is wonderful. Nothing has to be installed, and it is fast. With millions, it is too slow and too big. Then you take a real database. The nice thing is that databases stand behind the same Java interface. So you exchange the shelf, and your search stays as it is. Begin small, and change when it is really necessary. Many projects never get that far.""",
             dict(type="grid", rows=[["this store, in memory"], ["a real database"]], row_labels=["thousands of texts", "millions"], marks={"0,0": "ok", "1,0": "cold"}), "begin small, and exchange it when you must"),
        step("Wishes with a condition", "What to remember",
             """To sum up. An embedding store keeps texts, their places on the map, and facts about them. The map finds what is meant. A filter makes sure that conditions are kept, and it does that strictly. So never write without into a wish, make a condition out of it. Set a limit, so that the program may also find nothing, and look for it with your own texts. Save the result, and do the work only once. And start with the small shelf in memory. A database can come later, behind the same interface.""",
             flow(("conditions first", "bad"), ("then the map", "hi"), ("then the limit", "ok")), "strict where it matters, generous with words"),
    ]
