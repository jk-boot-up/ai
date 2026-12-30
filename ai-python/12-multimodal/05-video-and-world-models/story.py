"""The story of a network that closes its eyes."""

from course import bars, flow, step

TITLE = "Video and World Models"
SUBTITLE = "Somebody throws you a ball, and you know where it will be. In your head, a little film runs ahead. Can a network do that, too?"
ABOUT = """
We all carry a small world in our heads. It tells us that a glass will fall if we push it over the edge, before it happens.

Here, a network watches short films of a ball that bounces off walls. Nobody explains any physics to it. Then it closes its eyes, and dreams on. In its dreams, it can even try out what would happen if it did this or that.
"""
WORDS = [("world model", "a network that can guess what happens next"), ("video prediction", "painting the next picture"), ("rollout", "dreaming on for several steps"), ("latent state", "what it remembers, without painting it"), ("planning", "trying things out in the dream, and only then doing them")]
CODE = ["film", "paint", "find", "World", "learn", "off", "straight_on", "plan_ahead", "really"]
CASES = [("Time for one step of the dream, w weights", "O(w)", "O(w)", "O(w)"), ("Time for a plan, d dreams with s steps", "O(d · s · w)", "O(d · s · w)", "O(d · s · w)"), ("Error after s steps", "grows slowly", "grows", "grows quickly, if dreaming was never practised")]
SIZE = "model"
BIGGER = "Models that paint real films learn from millions of hours of video on thousands of graphics chips. Playing with a small finished one needs a graphics chip with about 24 GB."
MISTAKES = [("Testing only the next picture", "One step is easy. Whether it has understood the world only shows after many."), ("Trusting the dream for too long", "Small mistakes grow. Open your eyes from time to time, and plan anew."), ("Believing that it knows the laws of nature", "It knows what it has seen. Something new can surprise it completely.")]
USE = ["Robots, self-driving cars, games: wherever trying things out for real is expensive or dangerous"]
AVOID = ["If the rules are known exactly: then calculate them"]
EXERCISES = [("Why is always straight on so bad after 12 steps?", "It knows no walls. By then, the ball has long bounced off."), ("How many steps does the network dream for a plan with 200 dreams of 6 steps?", "1,200."), ("After one step, it is 0.1 dots off, and after twelve 1.6. Why does it grow?", "Each guess builds on the one before, together with its mistakes.")]
SOURCES = ["Ha and Schmidhuber, *World Models*, 2018; Hafner and others, *Mastering Diverse Domains through World Models*, 2023."]
HERO = 2


def steps():
    return [
        step("A small world", "A small world in your head",
             """Somebody throws you a ball. You do not run to where it is now, but to where it will be. In your head, a little film runs ahead. If a glass stands on the edge of a table, you feel already how it is going to fall. We all carry such a small world within us. Can a network have one, too? We give it a tiny one. A ball flies through a room, bounces off the walls, and now and then, somebody gives it a push to the left or the right. The network only sees pictures, each with one hundred and forty-four dots. It is not told that there is a ball in
             them.""", dict(type="group", items=[dict(type="grid", rows=[["", "", ""], ["o", "", ""], ["", "", ""]], cell_w=34, marks={"1,0": "hi"}), dict(type="grid", rows=[["", "o", ""], ["", "", ""], ["", "", ""]], cell_w=34, marks={"0,1": "hi"}), dict(type="grid", rows=[["", "", ""], ["", "", "?"], ["", "", ""]], cell_w=34, marks={"1,2": "new"})]), "where will it be next?"),
        step("Watch and guess", "Watch and guess",
             """How does it learn? In the same way as a language model. That one always guesses the next word, and this one guesses the next picture. It watches a film, remembers what has happened so far, and paints what comes next. Then it sees what was right. At first, the ball in its picture is three dots away from the real one, and that is a quarter of the room. After many films, it is less than a fifth of a dot. Nobody has explained to it what a wall is, or what speed means. But without having understood something about them, it could not paint so
             exactly.""", bars([("before", 3.0, "bad", "3.0"), ("after many films", .16, "ok", "0.16")], w=270, title="dots away from the real ball"), "it guesses the next picture, not the next word"),
        step("Dream on", "Dream on",
             """Now it closes its eyes. It has seen five pictures, and after that, it gets nothing more. It takes its own guess for the real picture, and guesses on from there. So it dreams. After six steps, the dreamed ball is still only a little more than half a dot away from the real one. For comparison, we take somebody who thinks that everything always goes straight on. They are almost three dots off, and after twelve steps, more than eight, because they know no walls. In the dream of the network, the ball bounces off the wall, just as it does in
             reality.""", dict(type="chart", x=(0, 12.5), y=(0, 9), xlabel="steps ahead", ylabel="dots off", xticks=[(1, "1"), (3, "3"), (6, "6"), (12, "12")], yticks=[(0, "0"), (4, "4"), (8, "8")], lines=[([(1, .2), (3, .9), (6, 2.8), (12, 8.3)], "bad", "straight on"), ([(1, .1), (3, .3), (6, .6), (12, 1.6)], "ok", "the dream")]), "in the dream, there are walls, too"),
        step("Dreaming has to be practised", "Dreaming has to be practised",
             """There is a small secret behind this. We train a second network that only ever watches with its eyes open. With the very next picture, it is even a little better than the first one. But after twelve steps of dreaming, it is two dots off, in place of one point six. Why? It is used to seeing the truth after every step. In the dream, it has to build on its own guesses, with all their little mistakes, and it has never learned that. It is like riding a bicycle with somebody holding on to the saddle. At some point, they have to let go while you are
             practising.""", dict(type="grid", rows=[["0.07", "2.0"], ["0.1", "1.6"]], row_labels=["only watched", "practised dreaming"], col_labels=["next picture", "12 steps ahead"], cell_w=130, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "somebody has to let go of the saddle"),
        step("Try it out in the dream", "Try it out in the dream",
             """What is all this good for? For planning! The ball is to go to a certain place, and we may give it six pushes. Which ones? In reality, we would have only one attempt. In the dream, we have as many as we like. The network dreams through two hundred different sequences of pushes, and we take the one that ended best. Then we do exactly that for real. Without any pushes, the ball ends four dots away from the goal, and with the plan, one and a half. A chess player does just the same: if I do this, then that will happen. Robots learn in this way without breaking
             anything.""", bars([("does nothing", 4.3, "bad", "4.3"), ("tries 200 dreams", 1.5, "ok", "1.5")], w=270, title="dots away from the goal"), "first in the head, and then for real"),
        step("Dream on", "What to remember",
             """To sum up. A network that guesses the next picture has to understand a bit of the world. If it takes its own guesses for real, it can dream on, and that has to be practised. The further it dreams, the less you can trust it. And in the dream, it can try out what would happen, before it does anything. With this, our models can see, hear, speak and look ahead. You now know how they are made. The next chapter is about how to work with them every day, and it begins with a very simple question: how do you talk to a
             model?""", flow(("watch", "cold"), ("dream on", "hi"), ("plan", "ok"), box_w=140), "a small world inside the network"),
    ]
