"""The story of words that move until they lie next to their friends."""

from course import bars, flow, step

TITLE = "Word Embeddings with PyTorch"
SUBTITLE = "Every word starts at a random place. Then it moves towards its neighbours and away from strangers."
ABOUT = """
You do not have to count the neighbours. You can let the words find their own places: each word tries to guess its neighbours, and whenever it is wrong, the points move a little.

That needs no large table, and it works with billions of words. Every language model begins with exactly such a table of points.
"""
WORDS = [("embedding layer", "a table: look up the row of a word"), ("one-hot", "a list of zeros with a single one"), ("skip-gram", "guess the neighbours from the word in the middle"), ("negative sampling", "random strangers as examples of no"), ("dimension", "how many numbers each word gets")]
CODE = ["Points", "texts"]
CASES = [("Time for one round, m meetings, k strangers, d numbers", "O(m · k · d)", "the same", "the same"), ("Looking a word up", "O(d)", "O(d)", "O(d)"), ("Space, v words", "O(v · d)", "O(v · d)", "O(v · d)")]
MISTAKES = [("Multiplying with a table of zeros and ones", "Just take the row. It is the same, and thousands of times faster."), ("Showing only true neighbours", "Then all words move to the same place. Strangers must push them apart."), ("Too few numbers", "In 2 numbers, there is not enough room for all the groups")]
USE = ["As the first layer of every network that reads words"]
AVOID = ["Training your own points on a few sentences, if there are ready-made ones"]
EXERCISES = [("80 words with 16 numbers each. How many weights are there?", "1,280."), ("Before learning, 10% are from the same group. Is that surprising?", "No. There are 80 words, and only 4 others in each group, so chance alone gives about 5%. A few hits come by luck."), ("Why are frequent strangers drawn a little less often than they occur?", "Otherwise \"the\" would nearly always be the stranger. That is what the power of 0.75 does.")]
SOURCES = ["Mikolov and others, *Distributed Representations of Words and Phrases and their Compositionality*, 2013."]
HERO = 2


def steps():
    return [
        step("A table to look things up", "A place for every word",
             """We have eighty words, and each of them gets sixteen numbers: its place in space. At first, these places are random. In the program, that is a simple table, and you look up the row of a word. In many books, you will read something complicated about a list full of zeros with a single one, by which you multiply. Do not be frightened. It comes out exactly the same, and in truth everybody just takes the row. The numbers in it are weights like all the others, so they can be
             learned.""", dict(type="grid", rows=[["0.03", "-0.11", "0.08", "..."], ["-0.05", "0.02", "0.14", "..."], ["0.09", "0.07", "-0.12", "..."]], row_labels=["cat", "dog", "door"], cell_w=76, marks={f"1,{c}": "ok" for c in range(4)}), "look up the row of a word"),
        step("Guess the neighbours", "Guess the neighbours",
             """How do the words find their proper places? With a little game. We take a word from a sentence, and one of its neighbours. The two should be close together, so both are pulled towards each other a bit. Then we draw five random strangers. They are pushed away. That happens with each of the seventy thousand meetings in our sentences. Pull friends closer, push strangers away. You know this from the suggestions for new friends at school. It is the very same
             idea.""", flow(("dog and feed: closer", "ok"), ("dog and paint: apart", "bad"), box_w=190), "pull friends closer, push strangers away"),
        step("Guess the neighbours", "They find each other",
             """Before learning, there is a complete mess. Closest to dog lie morning, dress and in. Only ten percent of the nearest words belong to the same group. After three rounds, everything is tidy. Closest to dog are cow, rabbit, cat and horse. Closest to Rome are Madrid, London, Paris and Berlin. And closest to green, black, blue, red and yellow. One hundred percent! Dog and cow never had to be in the same sentence for that. They just have the same friends, and so they ended up in the same
             place.""", bars([("before", 10, "bad", "10%"), ("after", 100, "ok", "100%")], w=300, top=100, title="nearest words from the same group"), "words with the same friends end up together"),
        step("How many numbers", "How much room do they need?",
             """How many numbers does a word need? With two, you could draw it on paper. But there is not enough room, and only half of it is tidy. With four numbers, it is eighty-one percent. With sixteen, everything is in its place. Think of a small room: you cannot keep the cooking, the travelling and the colours apart if there are only two walls. The more words and meanings there are, the more directions are needed. Large language models take several thousand numbers for every
             word.""", bars([("2 numbers", 48, "bad", "48%"), ("4 numbers", 81, "hi", "81%"), ("16 numbers", 100, "ok", "100%")], w=300, top=100, title="tidy"), "more directions, more room for meaning"),
        step("A word with few sentences", "Only three sentences",
             """How often must you hear a word before you understand it? We leave the word rabbit in only three sentences. That is really very little. And yet, it lands in the right place: next to cow, dog, cat and horse. Because the other words already know their places, three hints are enough. If you hear: we feed the rabbit every morning, then you know which corner it belongs in. In real texts, with tens of thousands of words, it is not that easy. But the principle
             holds.""", flow(("three sentences", "cold"), ("the others are in place", "hi"), ("next to the animals", "ok"), box_w=175), "the others show it the way"),
        step("Guess the neighbours", "What to remember",
             """To sum up. Every word gets a place in space, a row in a table. At first, the places are random. Then neighbours are pulled together, and random strangers are pushed apart. After a while, words that are used alike lie together. If there are too few numbers, it gets too crowded, so take enough of them. From here on, we no longer feed our networks with counts, but with points. Now they have to learn to read words one after another, in the right
             order.""", flow(("random places", "bad"), ("pull and push", "hi"), ("tidy", "ok"), box_w=150), "each word finds its place"),
    ]
