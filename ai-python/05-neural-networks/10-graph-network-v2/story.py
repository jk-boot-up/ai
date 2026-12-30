"""The story of a large school and its suggestions for new friends."""

from course import bars, flow, step

TITLE = "Graph Network with PyTorch"
SUBTITLE = "Six hundred pupils, and only the real friendships are written down. Then the network suggests new friends."
ABOUT = """
In a large school, most pupils do not know each other. A full table of everybody with everybody would be almost empty, so we store only the friendships that exist.

Then we try whether some friends should count more than others, and let the network guess who could become friends. That is how the suggestions in social networks work.
"""
WORDS = [("edge list", "two rows: who, and with whom"), ("sparse", "almost everything is empty, and only the rest is stored"), ("attention", "how much somebody counts is learned"), ("link prediction", "guessing connections that are missing"), ("negative sampling", "random strangers as examples of no")]
CODE = ["both_ways", "Average", "Attention", "new_friends"]
CASES = [("Time for one layer, n people, e friendships", "O(n + e)", "O(n + e)", "O(n²) if everybody knows everybody"), ("Space", "O(n + e)", "O(n + e)", "O(n²)"), ("Points for one pair", "O(1)", "O(1)", "O(n²) for all pairs")]
MISTAKES = [("A friendship is only stored in one direction", "Store both ways, or only one of them listens"), ("Hidden friendships are still used for listening", "Then the exam has been seen before"), ("Attention because it sounds better", "Compare it with the plain average first. Here, the average wins.")]
USE = ["Large networks of people, streets or molecules"]
AVOID = ["Millions of points at once on a small machine: take a few neighbours of each, at random"]
EXERCISES = [("A school has 600 pupils and 1,484 friendships. How long is the list?", "2 · 1,484 + 600 = 3,568, because everybody also hears themselves."), ("Random strangers might be friends after all. Is that bad?", "Rarely. In a large network, nearly all random pairs are strangers."), ("What does 50% mean when friends are compared with strangers?", "Tossing a coin.")]
SOURCES = ["Hamilton, Ying and Leskovec, *GraphSAGE*, 2017; Veličković and others, *Graph Attention Networks*, 2018; Kipf and Welling, *Variational Graph Auto-Encoders*, 2016."]
HERO = 1


def steps():
    return [
        step("A large school", "A table full of nothing",
             """The teacher has moved to a larger school, with six hundred pupils. If she draws a table of everybody with everybody, it has three hundred and sixty thousand fields. Almost all of them are empty, because nobody has six hundred friends. So she makes a list, and only writes down who is friends with whom. It has about three and a half thousand entries, a hundredth of the table. In a social network with a billion people, no table in the world would be large enough. But a list still
             works.""", bars([("the full table", 360000, "bad", "360,000"), ("the list", 3568, "ok", "3,568")], w=300, title="entries"), "write down only what is there"),
        step("Guess the interests", "Listening with a list",
             """With the list, listening is easy. We walk through it once, and for each entry, one pupil passes on to the other what they know. At the end, everybody divides by the number of their voices. We know the interest of sixty pupils, and guess the rest. Without friends, sixty-four percent are right. With them, it is ninety-one. That fits with what we know. And because we only walk along real friendships, it would be just as fast in a school with a thousand times more
             pupils.""", bars([("alone", 64, None, "64%"), ("with friends", 91, "ok", "91%")], w=300, top=100, title="guessed correctly"), "walk through the list once"),
        step("Guess the interests", "Should some friends count more?",
             """Not every friend is equally important. So there is a cleverer form, in which the network learns how much each friend should count. This is called attention, and you will hear a lot about it later. Is it better? In our school it is not! It reaches eighty-nine percent, and the plain average ninety-one. Even if fewer friends share an interest, the average stays ahead. There are simply too few examples to learn who is important. So remember: the cleverer idea does not win by itself. Always measure it against the simple
             one.""", dict(type="grid", rows=[["64%", "91%", "89%"], ["64%", "72%", "69%"]], row_labels=["8 of 10 are alike", "6 of 10 are alike"], col_labels=["alone", "average", "attention"], cell_w=100, marks={"0,1": "ok", "1,1": "ok"}), "here, the simple average wins"),
        step("Who could become friends", "Who could become friends?",
             """Now to a question that every social network asks. Who might know each other, but is not connected yet? We hide a tenth of the friendships. From the others, the network learns to give each pupil a few numbers, so that friends get similar ones. For this, it also needs examples of no. We just take random pairs, because they are nearly always strangers. Then every pair gets points: the more similar the numbers, the more points. Whoever has many points without being connected gets a
             suggestion.""", flow(("friends: be similar", "ok"), ("strangers: be different", "bad"), ("points for each pair", "hi"), box_w=185), "friends move closer, strangers move apart"),
        step("Who could become friends", "How good are the suggestions?",
             """We check it with the hidden friendships. We take a hidden one, and a random pair of strangers. Which of them gets more points? Before learning, the hidden friendship wins in fifty-three percent of the cases, so it is almost like tossing a coin. After learning, it is sixty-nine percent. That is clearly better than chance, but far from perfect. And it could not be perfect, for in our school friends are found with a lot of luck. Whoever promises you perfect suggestions has probably looked at the
             answers.""", bars([("tossing a coin", 50, None, "50%"), ("before learning", 53, "bad", "53%"), ("after learning", 69, "ok", "69%")], w=300, top=100, title="the hidden friendship wins"), "better than chance, but never perfect"),
        step("A large school", "What to remember",
             """To sum up. For large networks, store only the connections that exist, as a list. Then listening takes only as long as the list is. Attention lets some friends count more, but it needs enough examples, and here the plain average was better. If you want to suggest new connections, let friends become similar, and random strangers different. And always hide some of the connections for the exam. With that, you know the basics of neural networks. Now they are going to learn to
             see.""", flow(("a short list", "cold"), ("listen", "hi"), ("suggest", "ok"), box_w=140), "only what is there needs to be stored"),
    ]
