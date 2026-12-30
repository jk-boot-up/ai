"""The story of a new town with three cafes."""

import numpy as np
from cafes import GUESTS, year
from course import bars, flow, step

TITLE = "Bandits"
SUBTITLE = "Three cafes in a new town. Always go to the one you like, or try something else? You have to do both."
ABOUT = """
Until now, somebody always knew the right answer. From here on, nobody does. You can only try things out, and see what happens.

The smallest form of this is choosing between a few cafes. It contains the most important question of the whole chapter: when should you use what you know, and when should you try something new?
"""
WORDS = [("reinforcement learning", "learning from what happens after your own actions"), ("reward", "what you get: here, a good visit"), ("exploration", "trying something new"), ("exploitation", "using what you know"), ("regret", "how much was missed, compared with always the best choice"), ("multi-armed bandit", "a gambling machine with several arms; that is where the name comes from")]
CODE = ["Loyal", "Curious", "Hopeful", "Imaginative", "year"]
CASES = [("Time for one choice, k cafes", "O(k)", "O(k)", "O(k)"), ("Space", "O(k)", "O(k)", "O(k)"), ("Missed after n days", "imaginative: O(log n)", "curious: O(n), a small share each day", "loyal: O(n), if it is stuck with the wrong one")]
MISTAKES = [("Deciding for ever after one visit", "A single bad day says almost nothing"), ("Being equally curious for ever", "Then something is missed every day, even after years"), ("The cafes change over the years", "Then old visits must count less")]
USE = ["Choosing headlines, adverts, prices or medicines while you are still learning about them"]
AVOID = ["If today's choice changes what is possible tomorrow. Then you need the next projects."]
EXERCISES = [("A cafe was good 3 times out of 4. What does the imaginative guest think on average?", "(3 + 1) / (4 + 2) = 67%."), ("How much does the curious guest miss each day in the long run?", "10% of the days at random, and each time about 0.13 on average: roughly 0.013."), ("Why does a cafe that was never tried count as wonderful?", "So that everybody tries it at least once.")]
SOURCES = ["Robbins, 1952; Auer, Cesa-Bianchi and Fischer, 2002, for UCB; Thompson, 1933."]
HERO = 0


def steps():
    curves = {n: np.mean([year(GUESTS[n], 365, s)[1] for s in range(100)], axis=0) for n in ("loyal", "curious", "imaginative")}
    return [
        step("Three cafes", "New in town",
             """You have moved to a new town. There are three cafes on your street, and you would like to have a nice coffee every morning. In truth, one is good on half of all days, another on sixty percent, and the last one on seventy-five. But nobody tells you that. You can only go there and see. If you always go to the same one, you may miss the best. If you keep trying new ones, you often have bad coffee. What do you do? This question is behind everything in this
             chapter.""", bars([("Anna's", 50, None, "50%"), ("Blue Door", 60, None, "60%"), ("Corner", 75, "ok", "75%")], w=280, top=100, title="good days, but nobody knows"), "you can only find out by going there"),
        step("The loyal guest", "The loyal guest",
             """The first guest tries each cafe once. After that, he always goes where it was best so far. It sounds sensible. But then the best cafe happens to have a bad day, just when he is there for the first time. He never goes there again! We send two hundred of such guests into the town. After a year, one hundred and twenty-seven are at the best cafe. But seventy-three are stuck at a worse one, and they will never notice. They believe that they know the town, but they have only been
             unlucky.""", bars([("at Anna's", 31, "bad", "31"), ("at Blue Door", 42, "bad", "42"), ("at Corner", 127, "ok", "127")], w=290, title="where 200 loyal guests end up"), "one bad day, and never again"),
        step("Four guests and one year each", "The curious guest",
             """The next guest is a little cleverer. Mostly, she goes to her favourite cafe. But on one of ten days, she throws a dice and goes anywhere. So she notices sooner or later which one is best. After a year, she has been at the best one on two hundred and seventy days, and the loyal one on two hundred and twenty-eight. It is so simple that it is used everywhere. But it has a flaw. Even after ten years, she still throws the dice every tenth day, although she has long known the
             answer.""", flow(("nine of ten days: the favourite", "ok"), ("one day: throw a dice", "hi"), box_w=205), "a little bit of chance every day"),
        step("Four guests and one year each", "Hope and imagination",
             """There are two finer ways. The hopeful one gives each cafe a bonus, and the less she knows about it, the larger it is. So she goes to places that might still be great. The imaginative one does it differently. Every morning, he imagines how good each cafe could be, from what he has seen so far. If he knows little about one, his ideas vary wildly. If he knows it well, they hardly vary. Then he goes to the one he has just imagined as the best. He was at the best cafe on two hundred and ninety-eight days, more than all the
             others.""", bars([("loyal", 228, "bad", "228"), ("hopeful", 231, None, "231"), ("curious", 270, "hi", "270"), ("imaginative", 298, "ok", "298")], w=300, top=365, title="days at the best cafe"), "imagination beats all the others here"),
        step("One year of the imaginative guest", "Curious where it is worthwhile",
             """Let us look over his shoulder. After ten days, he has been to all of them about equally often. After fifty, he has been to the best one thirty-seven times, but to the weakest only three times. After a year, it is three hundred and thirty-three against eight. He still believes that the weakest is good on forty percent of the days. In truth, it is fifty, but he does not care! He knows enough to stay away from it. So he only spends his curiosity where it could be worthwhile. That is wise, also for
             people.""", dict(type="grid", rows=[["3", "3", "4"], ["3", "10", "37"], ["8", "24", "333"]], row_labels=["10 days", "50 days", "a year"], col_labels=["Anna's", "Blue Door", "Corner"], cell_w=100, marks={"0,2": "ok", "1,2": "ok", "2,2": "ok"}, title="visits"), "less and less curious, and only where it pays"),
        step("A longer time", "What was missed",
             """How do you measure who is better? We count what was missed: how many more good days you would have had if you had always known the best cafe. With the curious guest, it grows on and on: after three thousand days, forty-nine. With the imaginative one, the line gets flatter, and it is eighteen. In real life, this is about more than coffee. If you test two medicines, each day in the worse group costs health. So doctors use just such methods, in order to stop as early as
             possible.""", dict(type="chart", x=(0, 365), y=(0, 28), xlabel="days", ylabel="missed", xticks=[(100, "100"), (365, "365")], lines=[([(int(d), float(c[d])) for d in range(0, 365, 12)], m, n) for (n, c), m in zip(curves.items(), ("bad", "hi", "ok"), strict=True)]), "the flatter, the better"),
        step("Three cafes", "What to remember",
             """To sum up. When nobody knows the right answer, you have to try things out. If you only use what you know, you may be stuck with something worse for ever. If you only try new things, you never enjoy the best. So do both. The simplest way is a little chance on every day. It is better to be curious where you know little, and where it could be worthwhile. Here, each day stood alone. But what if today's step decides where you are standing
             tomorrow?""", flow(("use what you know", "ok"), ("try something new", "hi"), box_w=175), "you have to do both"),
    ]
