"""The story of four kinds of shelves."""

from course import bars, flow, step

TITLE = "Vector Index"
SUBTITLE = "Drawers, a net of paths, or only short notes? A finished library offers several kinds of shelves. Which one is the right one for you?"
ABOUT = """
You have built the drawers yourself. In practice, you take a finished library. It is quicker, and it knows more tricks: a net of paths from neighbour to neighbour, and short notes that need only a fraction of the memory.

Here, the same places go onto four kinds of shelves. You compare how much each of them finds, and how much room it needs.
"""
WORDS = [("HNSW", "a net of paths: walk from neighbour to neighbour until nobody is closer"), ("product quantisation", "write each place down roughly, with a few small numbers"), ("flat index", "no order at all: look at everything"), ("recall", "what share of the true neighbours was found"), ("refining", "compare the best rough results once more, but exactly")]
CODE = ["many", "all_of_them", "drawers", "short_notes", "paths", "megabytes", "found", "look_again"]
CASES = [("Time for a question with a net of paths, n places", "O(log n)", "O(log n)", "O(n), if the net is badly connected"), ("Time to build the net", "O(n · log n)", "O(n · log n)", "O(n²)"), ("Space for n places with d numbers", "O(n), with short notes", "O(n · d)", "O(n · d), and the paths as well")]
SIZE = "model"
BIGGER = "For 100 million places with 1,000 numbers, the exact ones alone need 400 GB of memory. With short notes, it is a few gigabytes, and the exact places stay on the disk."
MISTAKES = [("Training the drawers with too few examples", "The library then prints a warning. Give it at least 39 examples for each drawer."), ("Trusting short notes alone", "Fetch more than you need, and compare these exactly"), ("Forgetting to make all places equally long", "Otherwise, long ones win, even if they point in a different direction")]
USE = ["For large collections, when the search has to be quick or the memory is small"]
AVOID = ["For a few thousand texts: there, the honest shelf is quick, and always right"]
EXERCISES = [("A place has 64 numbers of 4 bytes each. How much smaller is it with 16 numbers of 1 byte?", "16 times: 16 bytes in place of 256."), ("Why does keeping more candidates in mind help?", "The search does not get stuck so easily in a place where all the neighbours are further away."), ("Which shelf do you take for 5,000 texts?", "The honest one. It is quick enough, and never misses anything.")]
SOURCES = ["Malkov and Yashunin, *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*, 2016; Douze and others, *The Faiss Library*, 2024."]
HERO = 2


def steps():
    return [
        step("The honest shelf", "The honest shelf",
             """You have built drawers with your own hands, and now you know how they work. For your real project, you go to the shop, and there are several shelves to choose from. We put the same sixty thousand places onto each of them, and ask the same two hundred questions. The first one is the honest shelf. It has no order at all, and it looks at everything. So it always finds all the true neighbours. It needs fifteen megabytes. This is our yardstick. Whoever wants to be quicker has to show how much they miss
             compared with it.""", flow(("the same places", "cold"), ("four shelves", "hi"), ("the same questions", "ok"), box_w=155), "the honest shelf is the yardstick"),
        step("Drawers from the shop", "Drawers from the shop",
             """The second shelf is an old friend. It has one hundred and twenty-eight drawers, and for each question, it opens the four nearest. That is only about three percent of all the places. Still, it finds ninety-five percent of the true neighbours. It hardly needs any more room than the honest one. In the library, all of this is three lines of program. But the knobs are the same as in our own version: how many drawers there are, and how many are opened. If you have not understood them, you will not be able to turn them. So it was worth building it
             ourselves.""", bars([("honest shelf", 100, "cold", "100%"), ("4 of 128 drawers", 95, "ok", "95%")], w=270, top=100, title="found"), "an old friend, now ready-made"),
        step("A net of paths", "A net of paths",
             """The third shelf works in quite a different way. Imagine that you are looking for a house in a strange town. You ask somebody, and they say: I do not know it, but my friend over there lives closer to it. You go there, and ask again. With each step, you get nearer, until nobody knows anyone who is closer. In this net, each place knows a few neighbours. To avoid getting lost, the search keeps several candidates in mind. With sixteen, it finds ninety-seven percent, and with sixty-four, practically everything. In return, it has to store the paths, and needs twenty-four
             megabytes.""", dict(type="chart", x=(0, 10), y=(0, 7), r=6, xticks=[], yticks=[], points=[(1, 1, "cold", "start"), (3, 2.4, "hi", ""), (4.8, 2, "hi", ""), (6.4, 3.6, "hi", ""), (8.4, 5.2, "ok", "the goal"), (2, 4.6, "dim", ""), (4.6, 5.4, "dim", ""), (7.4, 1.2, "dim", "")], segments=[(1, 1, 3, 2.4, "hi"), (3, 2.4, 4.8, 2, "hi"), (4.8, 2, 6.4, 3.6, "hi"), (6.4, 3.6, 8.4, 5.2, "hi"), (3, 2.4, 2, 4.6, "dim"), (6.4, 3.6, 4.6, 5.4, "dim"), (4.8, 2, 7.4, 1.2, "dim")]), "my friend lives closer to it"),
        step("Only short notes", "Only short notes",
             """The fourth shelf saves room. In place of the exact place, it only writes a short note. It is like saying, the house near the church, in place of the full address. Fifteen megabytes become two. But now, only forty-nine percent are found, because many houses are near the church. Is that useless? No, there is a trick. With the short notes, we fetch fifty candidates, which is more than we need. Then we look up the exact address of these fifty, and compare again. And now we have ninety-five percent. So a rough search and a second look
             belong together.""", bars([("short notes alone", 49, "bad", "49%"), ("and a second look", 95, "ok", "95%")], w=260, top=100, title="found"), "near the church, and then the exact address"),
        step("Save it and open it again", "Save it, and open it again",
             """Building such a shelf takes time. With many millions of places, it can take hours. So you build it once, and save it in a file. In the morning, the program opens the file, and is ready at once. We try it. All sixty thousand places are back, and the answers are the same as before. But note down which model the places came from. If you change the model later, all the places on the map move. Then the old shelf is worthless, and has to be built again. That sounds obvious, but it is one of the most common mistakes in
             practice.""", flow(("build it once", "cold"), ("save the file", "hi"), ("open it, and go", "ok"), box_w=145), "one shelf belongs to one model"),
        step("A net of paths", "What to remember",
             """To sum up. The honest shelf is always right, and for a few thousand texts, it is all you need. Drawers save most of the work, and need little extra room. A net of paths finds nearly everything very quickly, but needs more memory. Short notes are tiny, but only good together with a second look. There is no best shelf, only one that suits you. Measure what is found, and what it costs. Now we can find texts quickly. But what is a text, actually? A whole book, or a sentence? How to cut documents properly comes
             next.""", dict(type="grid", rows=[["all", "15 MB"], ["95%", "16 MB"], ["97% and more", "24 MB"], ["95%, looking twice", "2 MB"]], row_labels=["honest", "drawers", "paths", "short notes"], col_labels=["found", "room"], cell_w=135, marks={"0,0": "ok", "2,0": "ok", "2,1": "bad", "3,1": "ok"}), "choose the one that suits you"),
    ]
