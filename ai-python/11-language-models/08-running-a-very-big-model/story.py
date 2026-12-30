"""The story of a giant that needs a new home."""

from course import bars, flow, step

TITLE = "Running a Very Big Model"
SUBTITLE = "Some models are so large that they do not fit on any single chip. How do you plan their home, and how do several chips share the work?"
ABOUT = """
This project is about models that you cannot run on an ordinary computer. A large one needs 140 GB only for its weights, and even more if many people use it at the same time.

You still get to try everything out. The plan is calculated exactly, and the division of the work is rehearsed with small tables on pretended chips. At the end stands the command with which you would start it for real, and what you would need for that.
"""
WORDS = [("tensor parallelism", "all chips work on the same word, each with a strip of every table"), ("pipeline parallelism", "each chip has some of the floors, and hands its result on"), ("key-value cache", "what the model has to remember of all texts so far"), ("memory bandwidth", "how quickly the weights can be fetched from memory"), ("continuous batching", "whoever is finished makes room at once for the next")]
CODE = ["Plan", "for_weights", "for_notes", "chips", "pace", "side_by_side", "one_after_the_other", "queue", "command"]
CASES = [("Memory, w weights, p people with n words", "O(w)", "O(w + p · n)", "O(w + p · n): the notes become larger than the model"), ("Time for a word, c chips", "O(w / c)", "O(w / c + sending)", "O(w), if they mostly wait for each other"), ("Places that are busy", "all of them", "about four out of five, if everybody moves up", "a third, in fixed groups")]
BIGGER = "For the large model with 70 billion weights: 4 graphics chips with 80 GB each, 256 GB of ordinary memory and 200 GB of disk space. For the giant with 671 billion weights: 16 such chips. You can rent both by the hour."
NOTE = "The demo runs on any computer. It only pretends to have several chips. The last command starts the real model, and works only on a computer with four large graphics chips and the vLLM library."
MISTAKES = [("Planning only for the weights", "With many people and long texts, the notes need more room than the model"), ("Chips with a slow connection", "Side by side, they have to exchange something on every floor"), ("Buying before renting", "Rent such a computer for an hour first, and measure")]
USE = ["If the data may not leave the house, or if very many people use it"]
AVOID = ["If a small model is good enough, or if only a few questions come in: then a paid service is cheaper"]
EXERCISES = [("A model has 30 billion weights with 8 bits each. How much memory is that?", "30 GB."), ("The memory delivers 100 GB per second, and the weights take up 20 GB. How many words a second are possible?", "At most 5."), ("Why is the giant with experts quicker than one would expect?", "For each word, only 37 of its 671 billion weights have to be fetched.")]
SOURCES = ["Shoeybi and others, *Megatron-LM*, 2019; Kwon and others, *Efficient Memory Management for Large Language Model Serving with PagedAttention*, 2023."]
HERO = 4


def steps():
    return [
        step("Does it fit", "Does the elephant fit in?",
             """You want to keep an elephant. Before you buy one, you had better measure your garage. With very large models, it is the same. A small one with eight billion weights takes up sixteen gigabytes, or only four, if you store it less exactly. That may still fit into a good laptop. A large one with seventy billion needs one hundred and forty. And a giant with six hundred and seventy-one billion needs over one thousand three hundred gigabytes! No single chip in the world has that much room. So how do people run something like that
             anyway?""", bars([("small", 16, "ok", "16 GB"), ("big", 140, "hi", "140 GB"), ("giant", 1342, "bad", "1,342 GB")], w=260, title="only for the weights"), "measure the garage first"),
        step("What it has to remember", "And then come the guests",
             """The weights are not everything. A model has to remember something for every word that it has already read, or it would have to start again each time. For one person with eight thousand words, that is less than three gigabytes. But if fifty people are talking to it at once, it is one hundred and thirty-one. That is almost as much as the model itself! And if they all bring a whole book, it becomes more than one thousand six hundred. So a restaurant does not only need a kitchen. It also needs tables for the
             guests.""", bars([("1 person", 2.6, "ok", "2.6 GB"), ("50 people", 131, "hi", "131 GB"), ("50, with a book each", 1638, "bad", "1,638 GB")], w=240, title="notes for the big model"), "a kitchen alone is not a restaurant"),
        step("How many chips", "How many chips?",
             """Now we can plan. One large graphics chip has eighty gigabytes, and a little of it has to stay free. For the small model with fifty people, one is enough. The big one needs four. And here is a surprise. Even if we store it four times smaller, it still needs four! That is because the notes of the guests now take up most of the room, and they have not shrunk. For the giant, it is sixteen chips. Each of them costs as much as a car. So most people rent such computers by the hour, and do not buy
             them.""", bars([("small", 1, "ok", "1 chip"), ("big", 4, "hi", "4 chips"), ("giant", 16, "bad", "16 chips")], w=280, title="with fifty people"), "each costs as much as a car"),
        step("How fast", "What makes it slow?",
             """What do you think makes such a model slow? The calculating? No, it is the fetching! For every single word, all the weights have to be brought from memory once. It is like a cook who has to walk to the cellar for each pinch of salt. On a small computer, the small model manages about eighteen words in a second. The big one would only do two there. On four fast chips, it is fifty-seven. And the giant? It could be even faster, because it is a house full of experts. For each word, it fetches only a small part of its
             weights.""", bars([("big, small computer", 2, "bad", "2"), ("small, small computer", 18, "hi", "18"), ("big, 4 chips", 57, "ok", "57")], w=230, title="words a second"), "the way to the cellar takes the time"),
        step("A rehearsal", "Side by side, or one after the other",
             """How do several chips share the work? There are two ways. Side by side: every table is cut into strips, and each chip gets one. They all work on the same word, and add up their parts at the end. Or one after the other: the first chip does the lower floors, and hands its result on to the next. We rehearse both with four pretended chips. The result is exactly the same as with one alone. But side by side, they have to send each other eight times as much. So these chips have to be very closely
             connected.""", dict(type="group", items=[dict(type="grid", rows=[["1", "2", "3", "4"]], cell_w=36, cell_h=110, marks={"0,0": "ok", "0,1": "hi", "0,2": "cold", "0,3": "new"}, title="side by side"), dict(type="grid", rows=[["4"], ["3"], ["2"], ["1"]], cell_w=150, cell_h=28, marks={"3,0": "ok", "2,0": "hi", "1,0": "cold", "0,0": "new"}, title="one after the other")]), "strips, or floors"),
        step("Nobody has to wait", "Nobody has to wait",
             """Such chips are expensive, so they should never be idle. Sixty-four people ask questions. Some answers are short, and some are very long. If we always take eight people together, everybody waits for the slowest. Only thirty-five percent of the places are busy then. It is like a boat that only leaves when all the passengers have come back. We can do better. As soon as somebody has finished, the next person gets in. Now eighty-two percent of the places are busy, and everything is done in less than half the time. All large services work in this
             way.""", dict(type="group", items=[bars([("in groups", 35, "bad", "35%"), ("moving up", 82, "ok", "82%")], w=140, top=100, title="places busy"), bars([("in groups", 2860, "bad", "2,860"), ("moving up", 1220, "ok", "1,220")], w=140, title="steps")]), "whoever is finished makes room"),
        step("Start it for real", "What to remember",
             """To sum up. For a very large model, you need room for the weights, and also for what it remembers of all the people. How fast it is depends above all on how quickly the weights can be fetched. Several chips share the work side by side, or floor by floor, and the result stays the same. And if everybody moves up at once, hardly anything stands idle. Our plan would really work, with four large graphics chips. But most of us will never need a giant. A small model that has learned the right things is often enough. And how it learns to answer comes
             next.""", flow(("measure", "cold"), ("divide", "hi"), ("rent, and start", "ok"), box_w=145), "first the plan, and then the elephant"),
    ]
