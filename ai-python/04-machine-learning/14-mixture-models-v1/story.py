"""The story of a shoe seller and a pile of foot lengths."""

import numpy as np
from course import bars, flow, step
from demo import feet
from mixture import begin, history

TITLE = "Mixture Models"
SUBTITLE = "Two kinds of feet are hidden in one long list. Two bell curves find each other, by going back and forth."
ABOUT = """
k-means says: this foot belongs to a child, full stop. A mixture model says: 87% child, 13% adult. That is more honest, above all in the middle, where both are possible.

The way it learns is famous. To know the bells, you must know who belongs where. To know who belongs where, you must know the bells. So you guess one, improve the other, and go back and forth. This is called EM, and it is used wherever something important is hidden.
"""
WORDS = [("mixture", "several bell curves, each with its own share"), ("hidden, or latent", "something that nobody has written down, such as child or adult"), ("E step", "for each value: how much does it belong to each bell?"), ("M step", "for each bell: a new middle, width and share"), ("soft grouping", "belonging a little to several groups"), ("log-likelihood", "how well the bells explain the values")]
CODE = ["Mixture", "improve", "history", "begin"]
CASES = [("Time, n values, k bells, r rounds", "O(n · k): clearly apart", "O(n · k · r)", "hundreds of rounds, if the bells overlap a lot"), ("Space", "O(n · k)", "O(n · k)", "O(n · k)"), ("Quality", "clearly separate bells", "overlapping bells", "a bell shrinks onto one single value, or the start was bad")]
MISTAKES = [("A bell collapses onto a single value", "Do not let the width become smaller than some limit"), ("One start only", "It climbs the nearest hill, and not always the highest"), ("Turning 51% into a plain yes", "Keep the doubt. That is what this model is for.")]
USE = ["When kinds overlap, and doubt is worth something", "When you want to make up new, similar values"]
AVOID = ["Values that are not shaped like bells at all"]
EXERCISES = [("A foot is 23 cm long. Child or adult?", "Probably an adult, with 68%."), ("Why is the width of both bells the same at the beginning?", "Because we know nothing yet. The first round changes it."), ("What does k-means have to do with this?", "It is the hard version: each value belongs completely to one group, and all widths are equal.")]
SOURCES = ["Dempster, Laird and Rubin, *Maximum Likelihood from Incomplete Data via the EM Algorithm*, 1977.", "The feet are made up."]
HERO = 3
X = feet()[0]
ROUNDS = history(X, begin(X, 2))


def curve(m=None, split=True):
    grid = np.linspace(14, 31, 69)
    share = np.histogram(X, bins=np.arange(14, 32))[0] / len(X)
    p = dict(type="chart", x=(14, 31), y=(0, .2), xlabel="centimetres", yticks=[], segments=[(14.5 + i, 0, 14.5 + i, float(v), "dim") for i, v in enumerate(share)], points=[(14.5 + i, float(v), None) for i, v in enumerate(share)], r=3)
    if m is not None:
        h = m.heights(grid)
        p["lines"] = [([(float(g), float(v)) for g, v in zip(grid, h[:, k], strict=True)], mark) for k, mark in enumerate(("hi", "cold"))]
    return p


def steps():
    return [
        step("Foot lengths", "A pile of feet",
             """A shoe seller has measured four hundred feet, and written the lengths into a long list. Unfortunately, he forgot to note which ones belonged to children and which to adults. On average, the feet are almost twenty-four centimetres long. But what use is that? If he orders only this size, it fits hardly anybody. If we draw how often each length appears, we see a large hill on the right, and a smaller one on the left. There seem to be two kinds of feet, mixed together. Can we take the mixture apart
             again?""", curve(), "how often each length appears"),
        step("Back and forth", "The hen and the egg",
             """The lengths of one kind usually form a bell curve. So we are looking for two bells. If we knew which feet belong to children, it would be easy: calculate their average and their width, done. And if we knew the two bells, it would be easy to say which foot belongs to whom. But we know neither! It is like the hen and the egg. The way out is surprisingly bold. We simply guess two bells, somewhere, and equally wide. That is certainly wrong, but it is a
             beginning.""", curve(ROUNDS[0]), "two guessed bells"),
        step("Back and forth", "Back and forth",
             """Now it goes back and forth. First we ask each foot: how much do you belong to the left bell, and how much to the right one? A foot of twenty centimetres says: mostly to the left. One in the middle says: half and half. Then we let the bells move. Each one takes the average of its feet, and each foot counts as much as it belongs there. Then we ask the feet again. After five rounds, the left bell has moved to twenty point six, and it has become narrower. With every round, the bells explain the list better, never
             worse.""", curve(ROUNDS[5]), "after five rounds"),
        step("Back and forth", "The bells have found their places",
             """After about twenty rounds, nothing moves any more. The left bell stands at nineteen point eight centimetres, and holds thirty-five percent of the feet. Those are the children. The right one stands at twenty-six, with sixty-five percent. In truth, we had made up these feet with twenty and twenty-six centimetres, and sixty-four percent were adults. The computer never saw that. It has worked it out only from a list of numbers without any
             note.""", curve(ROUNDS[-1]), "children on the left, adults on the right"),
        step("Who belongs where", "A bit of both",
             """And now we can ask about a single foot. Nineteen centimetres: certainly a child. Twenty-seven: certainly an adult. But twenty-two? Eighty-seven percent child. Twenty-three? Sixty-eight percent adult. A foot of this length may really belong to either. k-means would have drawn a hard border, and claimed to know it exactly. This model admits its doubt. And that is useful. If the seller is not sure, he can simply ask.""",
             bars([("19 cm", 0, "hi", "0% adult"), ("22 cm", 13, "hi", "13% adult"), ("23 cm", 68, "new", "68% adult"), ("24 cm", 97, "cold", "97% adult"), ("27 cm", 100, "cold", "100% adult")], w=280, top=100), "in the middle, it admits its doubt"),
        step("New feet from the model", "It can make up feet",
             """There is something else that this model can do. It can make up new feet! We roll a die to choose one of the bells, and then draw a length from it. Out come twenty-six point six, twenty-five point two, twenty point seven. These feet do not exist, but they could. A model that has understood how the data come about can make new ones. Remember this idea. The programs that paint pictures and write texts today work in the same spirit, only on an enormous
             scale.""", flow(("choose a bell", "cold"), ("draw a length", "hi"), ("a new foot", "ok"), box_w=160), "who understands the mixture can make new ones"),
        step("Back and forth", "What to remember",
             """To sum up. Sometimes two kinds are hidden in one list, and nobody has written down which is which. A mixture model describes them by several bell curves. It guesses the bells, asks each value where it belongs, moves the bells, and repeats that until nothing changes. The answer is not a hard yes or no, but a share for each kind. And since the model has understood how the values come about, it can even make up new
             ones.""", flow(("where do you belong?", "cold"), ("move the bells", "hi"), back="back and forth", box_w=190), "guess, ask, move, and repeat"),
    ]
