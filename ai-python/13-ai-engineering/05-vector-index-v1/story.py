"""The story of a million places and a few open drawers."""

from course import bars, flow, step

TITLE = "Vector Index"
SUBTITLE = "In a large library, you do not walk past every book. You go to the right shelf. A search by meaning can do that, too."
ABOUT = """
A search by meaning compares the question with every text. With a few recipes, that is no problem. With a million texts, it is a lot of work for each single question.

Here, you sort a million places into a thousand drawers, and open only a few of them. That is more than a hundred times less work, but now and then, a neighbour is missed. You see how to find a good balance.
"""
WORDS = [("vector index", "an order that makes searching among many places quick"), ("approximate nearest neighbour", "nearly always the nearest, but without a guarantee"), ("inverted file index", "the drawers: for each centre, a list of who belongs to it"), ("recall", "what share of the true neighbours was found"), ("k-means", "a way of finding good centres for the drawers")]
CODE = ["many", "look_at_all", "nearest", "Drawers", "Drawers.sizes", "Drawers.search", "Drawers.add", "compare"]
CASES = [("Time for a question, n places, c drawers, p opened, d numbers", "O((c + n · p / c) · d)", "the same", "O(n · d), if everything lies in one drawer"), ("Time to sort them in", "O(n · c · d)", "O(n · c · d)", "O(n · c · d)"), ("Space", "O(n · d)", "O(n · d)", "O(n · d)")]
NOTE = "The million places are made by the program, in crowds, as they are typical of real texts."
BIGGER = "A million places with 32 numbers need 128 MB. A real model often gives 1,000 numbers or more: then the same million needs 4 GB, and it is better to have 16 GB of memory, or to shorten the numbers."
MISTAKES = [("Never measuring what is missed", "Compare with the honest search now and then. Otherwise, nobody notices it."), ("Using it for a few thousand texts", "Looking at all of them is quick enough there, and always right"), ("Never sorting anew", "If the texts change, the old drawers no longer fit")]
USE = ["From about a hundred thousand texts upwards, and with many questions"]
AVOID = ["If not a single hit may be missed, for example when looking for evidence"]
EXERCISES = [("There are a million places in 1,000 drawers. How many do you look at with 5 open drawers?", "About 5,000, and the 1,000 centres as well."), ("What happens if you open all the drawers?", "The result is exact, but it takes a little longer than without any drawers."), ("Why can the nearest neighbour lie in a different drawer?", "The question may lie close to the edge. Its neighbour is then just on the other side.")]
SOURCES = ["Sivic and Zisserman, *Video Google*, 2003; Jégou and others, *Product Quantization for Nearest Neighbor Search*, 2011."]
HERO = 2


def steps():
    return [
        step("A million places", "Walking past every book",
             """Imagine a library with a million books. You are looking for something about bees. Would you begin at the door and take every single book into your hand? Of course not. But that is exactly what our search by meaning has done so far. It compared the question with every text. With eighteen recipes, nobody notices. With a million texts, one single question costs thirty-two million multiplications. If a thousand people ask at the same time, even a fast computer begins to sweat. So how do we find the right books without looking at all of
             them?""", bars([("18 recipes", .4, "ok", "a few hundred"), ("a million texts", 32, "bad", "32 million")], w=230, title="multiplications for one question"), "every question walks past everything"),
        step("Sorted into drawers", "A thousand drawers",
             """We do what every library does, and sort. But by what? There are no headings such as animals or cooking, only places on a map. So we let the computer find its own drawers. It puts a thousand flags somewhere on the map. Each text goes to the nearest flag. Then each flag moves to the middle of its texts, and the whole thing starts again. After a few rounds, the flags stand in good places. Each one is now a drawer, with about a thousand texts in it. This is a lot of work, but it is done only
             once.""", dict(type="chart", x=(0, 10), y=(0, 10), r=5, xticks=[], yticks=[], points=[(1.5, 8, "cold", ""), (2.5, 7.2, "cold", ""), (1.8, 6.6, "cold", ""), (2, 7.4, "hi", "flag"), (7.4, 8.2, "cold", ""), (8.4, 7.4, "cold", ""), (7.6, 6.8, "cold", ""), (7.9, 7.6, "hi", "flag"), (4.6, 2.6, "cold", ""), (5.6, 1.8, "cold", ""), (4.8, 1.2, "cold", ""), (5, 2, "hi", "flag")]), "each text goes to the nearest flag"),
        step("Open only the nearest", "Open only the nearest",
             """Now somebody asks a question. First, we compare it only with the thousand flags. Then we open the eight nearest drawers, and look only at what is in there. All the other drawers stay closed. In place of a million texts, we look at about nine thousand. That is less than one in a hundred! And what did we find? Eight of the ten true neighbours. Two are missing. They were in a drawer that we did not open. Perhaps the question was close to the edge, and its neighbour was just on the other side of the
             border.""", flow(("the question", "cold"), ("nearest flags", "hi"), ("open 8 drawers", "hi"), ("the best in there", "ok"), box_w=125), "992 drawers stay closed"),
        step("How many drawers", "How many drawers do we open?",
             """How many drawers should we open? That is for you to decide. We try it with a hundred questions. With one single drawer, we already find seventy-six percent of the true neighbours. With four, it is eighty-eight percent, and with sixteen, ninety-six. With sixty-four, we find practically all of them, and we have still looked at less than seven percent of the texts. So there is a knob. Turned to one side, it is quicker, and to the other side, more thorough. Nobody can tell you the right setting. It depends on how bad it is if something is
             missing.""", bars([("1 drawer", 76, "bad", "76%"), ("4 drawers", 88, "hi", "88%"), ("16 drawers", 96, "ok", "96%"), ("64 drawers", 100, "ok", "100%")], w=280, top=100, title="true neighbours found"), "a knob between quick and thorough"),
        step("Something new arrives", "A new subject",
             """The library is growing. A hundred thousand new texts arrive, about something that did not exist before. Each one goes into the nearest drawer. That is quick, but the flags are still standing where they stood for the old books. For the new subject, there is no drawer of its own. So its texts are scattered over many drawers, and some of these become very full. If we now ask about the new subject, and open four drawers, we find only sixty-one percent, in place of eighty-eight. There is no error message. It just gets worse, quietly. From time to time, the flags have to be set
             anew.""", bars([("old subjects", 88, "ok", "88%"), ("the new subject", 61, "bad", "61%")], w=280, top=100, title="found with 4 open drawers"), "it gets worse without telling you"),
        step("Open only the nearest", "What to remember",
             """To sum up. Comparing a question with everything is honest, but expensive. So we sort all the texts into drawers once, and open only the nearest ones. That saves nearly all of the work. In return, a neighbour is missed now and then. How often, that depends on how many drawers you open, and you should measure it. And when new subjects arrive, the drawers have to be sorted again. There are other clever orders, too, for example a net of paths from neighbour to neighbour. A finished library offers them all, and we will use one
             next.""", flow(("sort once", "cold"), ("open a few", "hi"), ("nearly always right", "ok"), box_w=150), "do not walk past every book"),
    ]
