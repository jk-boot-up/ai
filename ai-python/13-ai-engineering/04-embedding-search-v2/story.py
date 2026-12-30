"""The story of a finished map, and of twelve hungry people."""

from course import bars, flow, step

TITLE = "Embedding Search"
SUBTITLE = "A finished model has read far more than we could ever tell it. It knows that a cold calls for tea. Or does it?"
ABOUT = """
In the version by hand, the computer learned from our own few sentences. A finished model has learned from millions of pairs of texts. It also understands words in a sentence, and questions that nobody has foreseen.

Here, a small real model searches twelve recipes. It is impressive, but not perfect, and you will see exactly where it goes wrong, and what helps.
"""
WORDS = [("sentence embedding", "one place on the map for a whole sentence"), ("cosine similarity", "how much two directions agree"), ("top k", "taking the first few results, and not only the first one"), ("polysemy", "one word with several meanings, such as bank"), ("out of domain", "a question that has nothing to do with the collection")]
CODE = ["places", "alike", "Shelf", "Shelf.search", "score"]
CASES = [("Time for the place of a text with n pieces", "O(n²)", "O(n²)", "O(n²), but n is limited"), ("Time to search r recipes with d numbers", "O(r · d)", "O(r · d)", "O(r · d)"), ("Space", "O(r · d)", "O(r · d)", "O(r · d)")]
NOTE = "The places really come from a small open model with 23 million weights. They are kept in the file places.json, so the project also runs without the model."
BIGGER = "The small model needs only about 45 MB, and runs on any computer. Better ones with a few hundred million weights need 1 to 2 GB."
BEFORE = [("If you like: ask the real model", "Without this step, the recorded places are used. With it, a small open model works them out on your computer. Install Ollama first. The download has about 45 MB.", "ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Only taking the first result", "Here, the first one is often wrong, but something good is always among the first three"), ("Believing that a high number means it is right", "The numbers can only be compared with each other, and each model has its own scale"), ("Comparing places from two models", "Each model has its own map. Never mix them.")]
USE = ["If people ask in their own words, and you have no data of your own to learn from"]
AVOID = ["For names, numbers and strict conditions. Combine it with a search for words there."]
EXERCISES = [("A recipe has 384 numbers of 4 bytes each. How much room do a million recipes need?", "About 1.5 GB."), ("Why does the question about the tyre get a recipe at all?", "Something is always the nearest. Only the low number shows that it does not fit."), ("Why does the word bank get different places here?", "The model reads the whole sentence, and the neighbours decide the meaning.")]
SOURCES = ["Reimers and Gurevych, *Sentence-BERT*, 2019; Wang and others, *MiniLM*, 2020."]
HERO = 1


def steps():
    return [
        step("A finished map", "A finished map",
             """In the version by hand, we told the computer six thousand sentences about food, and it drew a map from them. It was a very small world. Now we take a finished model. It has learned from a huge number of pairs of texts that belong together, for example questions and their answers. We give it twelve recipes, and it gives each of them a place on its map. Each place consists of three hundred and eighty-four numbers. That is about as much as a page of text. The model itself is tiny, smaller than ten photos from your telephone, and it runs on every
             laptop.""", flow(("a recipe", "cold"), ("a finished model", "hi"), ("384 numbers", "ok"), box_w=145), "somebody else has already drawn the map"),
        step("Words in a sentence", "Bank and bank",
             """What can it do that ours could not? It reads whole sentences. Take the word bank. You can sit on the bank of a river, or you can take your money to a bank. In our own map, this word would have had one single place. We compare three sentences. She sat on the bank of the river. They were fishing at the water's edge. The bank raised its interest rates. The first two do not share any important word, and still, they are closer to each other than the two with the same word. The model does not look at the word. It looks at what is
             meant.""", bars([("the water's edge", .36, "ok", "0.36"), ("the bank with money", .27, "bad", "0.27")], w=260, top=1, title="how close to the bank of the river"), "the neighbours decide what a word means"),
        step("Hungry people", "Hungry people",
             """Now the hungry people come. One of them likes it really spicy. The model suggests the fish curry, although the recipe only talks about chillies and ginger. Very good! The next one has a cold, and wants something that warms them up. The first suggestion is scrambled eggs. Hm. Then lemonade with ice, and only in third place the peppermint tea. Somebody has just got up, and wants to eat something. Fish curry, says the model, and lemonade. And only then the porridge. So it is not magic. It has a rough feeling for what fits, but it has never been
             hungry.""", dict(type="grid", rows=[["fish curry", "tea", "tomato salad"], ["eggs", "lemonade", "tea"], ["fish curry", "lemonade", "porridge"]], row_labels=["really spicy", "I have a cold", "just got up"], col_labels=["first", "second", "third"], cell_w=105, marks={"0,0": "ok", "1,0": "bad", "1,1": "bad", "1,2": "ok", "2,0": "bad", "2,1": "bad", "2,2": "ok"}), "a rough feeling, and never been hungry"),
        step("How often is it right", "How often is it right?",
             """We count. Twelve people ask, and in seven cases, the very first suggestion fits. That is a little more than half. Disappointing? Now we look at the first three suggestions, and not only at the first. Something fitting is among them for all twelve! This is typical of a search by meaning. The right thing is nearly always near the top, but often not at the very top. So do not show people only one result. Or let somebody take a second, closer look at the first few. That is such a good idea that it gets a project of its
             own.""", bars([("the first one fits", 7, "bad", "7 of 12"), ("one of the first three", 12, "ok", "12 of 12")], w=260, top=12), "near the top, but not always first"),
        step("The small word again", "The small word again",
             """Do you remember the trap? A cake with chocolate, and a cake without chocolate. Our own map did not know the word without at all. This model knows it. Does that help? For the cake without chocolate, it still suggests the chocolate cake. It is a little less sure, but nothing else comes even close. For the model, both questions are nearly the same, because both are about chocolate and cake. So this is not a childhood disease that goes away with a better model. A map shows what something is about. Whether you want it or not cannot be shown on a
             map.""", bars([("with chocolate", .75, "ok", "0.75"), ("without chocolate", .66, "bad", "0.66")], w=260, top=1, title="how well the chocolate cake fits"), "still the chocolate cake"),
        step("Far away from everything", "Far away from everything",
             """What happens if somebody asks something quite different? How do I change a tyre? We only have recipes. But the search always finds something, because something is always the nearest. It suggests porridge. Fortunately, there is a warning sign. The number is very low, zero point one four. For a dessert with fruit, it was zero point five one, and the apple tart was right. So if all the numbers are low, it is better to say: I have nothing for that. Where the limit lies, you have to try out, because every model has its own
             scale.""", bars([("a dessert with fruit", .51, "ok", "0.51"), ("change a tyre", .14, "bad", "0.14")], w=260, top=1, title="how well the best recipe fits"), "something is always the nearest"),
        step("Words in a sentence", "What to remember",
             """To sum up. A finished model has a map that is far richer than ours. It looks at the whole sentence, and not at single words. It finds fitting things without having to be trained first. But the best result is not always in the first place, so look at the first few. It stumbles over small words such as without. And it always finds something, even if nothing fits, so watch the number. With twelve recipes, we simply compared all of them. With a million, that takes too long, and there is a trick for it that comes
             next.""", flow(("a question", "cold"), ("the nearest few", "hi"), ("good enough?", "ok"), box_w=145), "a good map, but not a perfect one"),
    ]
