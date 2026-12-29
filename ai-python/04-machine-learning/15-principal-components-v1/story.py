"""The story of a lamp, a leaf and five school marks."""

import numpy as np
from course import bars, flow, step
from demo import leaves
from shadow import Shadow

TITLE = "Principal Components"
SUBTITLE = "Turn the lamp until the shadow shows as much as possible. Then a few numbers say almost everything."
ABOUT = """
A teapot throws a shadow on the wall. From one side you see only a round blob, from another the handle and the spout. The shadow is always flat, but some shadows show much more than others.

Data with many columns are like that teapot. Principal component analysis finds the directions in which the things differ most, and throws the rest away. Often five columns really say only two things.
"""
WORDS = [("principal component", "a direction in which the things differ as much as possible"), ("variance", "how far the points are spread out"), ("projection", "the shadow of the points on a line or a plane"), ("covariance", "how two columns move together"), ("eigenvector", "a direction that a matrix only stretches and does not turn"), ("power iteration", "applying a matrix again and again until only its strongest direction is left")]
CODE = ["spread_along", "strongest", "Shadow"]
CASES = [("Time, n rows, k columns, d directions", "O(n · k²)", "O(n · k² + d · k² · rounds)", "O(n · k² + d · k² · rounds): two directions equally strong need many rounds"), ("Space", "O(k²)", "O(k²)", "O(k²)"), ("Quality", "columns that move together", "a few strong directions", "all columns independent: every direction is equally important")]
MISTAKES = [("Columns with different units", "Grams with large numbers win over metres. Bring all to one scale first."), ("Forgetting to take away the average", "Then the first direction just points to the middle of the data"), ("Reading a meaning into every direction", "Only the first few are worth a name. The last ones are chance.")]
USE = ["Drawing data with many columns on a flat page", "Making tables smaller before learning"]
AVOID = ["Bent shapes: a straight lamp cannot unroll a rolled-up carpet", "When the small differences are the ones that matter"]
EXERCISES = [("All leaves have the same shape and differ only in size. How many directions are needed?", "One: the size."), ("Two columns are exactly the same. What do you see?", "One direction has a spread of zero."), ("Why is the best direction not simply the length?", "The width grows with it. A slanted direction catches both.")]
SOURCES = ["Pearson, 1901; Hotelling, 1933.", "The leaves and the marks are made up."]
HERO = 2
X = leaves()
ONE = Shadow(1).fit(X)


def picture(direction=None, shadow=False, mark="ok"):
    pts = [(float(a), float(b), None if shadow else "cold") for a, b in X]
    p = dict(type="chart", x=(1, 15), y=(0, 8), xlabel="length", ylabel="width", points=pts, r=4)
    if direction is not None:
        d = np.asarray(direction, dtype=float) / np.linalg.norm(direction)
        m = X.mean(axis=0)
        reach = min(6.4 / max(abs(d[0]), 1e-9), 3.8 / max(abs(d[1]), 1e-9))
        p["lines"] = [([tuple(map(float, m - reach * d)), tuple(map(float, m + reach * d))], mark)]
        if shadow:
            foot = m + ((X - m) @ d)[:, None] * d
            p["segments"] = [(float(a), float(b), float(u), float(v), "dim") for (a, b), (u, v) in zip(X, foot, strict=True)]
            p["points"] = pts + [(float(u), float(v), "hi") for u, v in foot]
    return p


def steps():
    return [
        step("Leaves in two numbers", "A teapot and its shadow",
             """Hold a teapot in front of a lamp. On the wall, you see its shadow. If the lamp shines from above, the shadow is a round blob, and nobody recognises the teapot. If it shines from the side, you see the handle and the spout, and you know at once what it is. The shadow is always flat. But one shadow tells you far more than another. Now to something simpler: sixty leaves. For each, we have measured the length and the width. Those are two numbers. Could one number do, if we choose the right
             shadow?""", picture(), "sixty leaves, two numbers each"),
        step("Turn the lamp", "Turn the lamp",
             """A shadow on a line is easy to make: each leaf falls straight onto the line. Now we turn the line, and look at how far apart the shadows are. If we only look at the length, their spread is four point six. If we only look at the width, it is one point three. Straight across, all of them fall almost onto the same place, and the spread is nearly zero. We would no longer see any difference between the leaves. That is the round blob. Good shadows are spread out as far as
             possible.""", bars([("across", .16, "bad", "0.16"), ("only the width", 1.27, None, "1.27"), ("only the length", 4.61, "hi", "4.61"), ("the best line", 5.72, "ok", "5.72")], w=310, title="how far the shadows are apart"), "the further apart, the more you see"),
        step("Turn the lamp", "The best direction",
             """The best direction lies right along the cloud, a bit slanted. Its spread is five point seven, more than for the length alone. It is made of two parts of length, and one part of width. What does it mean? It is simply the size of the leaf. Long leaves are also wide. Nobody has measured the size, and there is no column with this name. The computer has discovered it. This direction is called the first principal
             component.""", picture(ONE.directions[0], shadow=True), "each leaf falls onto the best line"),
        step("One number in place of two", "One number is enough",
             """Now we write down only one number for each leaf: its place on this line. The first leaf gets almost zero, so it is of average size. Can we calculate back? From this one number, we get a length of eight point three, and a width of four point one centimetres. In truth, it was eight point one and four point five. That is close! The single number holds ninety-seven percent of all the differences. What is lost are the small whims: one leaf is a little narrower, and another a little
             wider.""", flow(("8.1 and 4.5", "cold"), ("+0.09", "hi"), ("8.3 and 4.1", "ok"), box_w=150), "from two numbers to one, and back"),
        step("Five marks", "Five marks, two gifts",
             """With two columns, that is a nice game. With more, it becomes powerful. Two hundred pupils have marks in algebra, geometry, physics, poetry and history. Five numbers each. Nobody can draw that. But the first direction already holds fifty-eight percent of all the differences, and the second thirty-six. Together, that is ninety-four percent. The other three are hardly worth mentioning. So five marks really tell only two
             things.""", bars([("first direction", 58.4, "ok", "58.4%"), ("the next", 36.0, "ok", "36.0%"), ("another", 2.4, None, "2.4%"), ("another", 1.8, None, "1.8%"), ("the last", 1.5, None, "1.5%")], w=310, top=70), "two directions tell 94 percent"),
        step("What the directions mean", "What do they mean?",
             """Which two things? In the first direction, all five subjects have the same sign. Whoever is far ahead there is good at everything. In the second one, poetry and history pull one way, and the three subjects with numbers pull the other way. So it tells whether somebody is more a friend of words or of numbers. The computer has not given them these names. That was us. It only found out in which directions the pupils differ. The meaning is something that we have to find, and sometimes there is
             none.""", dict(type="heat", rows=[[.53, .52, .52, .30, .31], [-.27, -.25, -.23, .66, .62]], row_labels=["good at all", "words, not numbers"], col_labels=["algebra", "geometry", "physics", "poetry", "history"], cell=84, cell_h=48, fmt="%+.2f"), "the names come from us"),
        step("Turn the lamp", "What to remember",
             """To sum up. Data with many columns are like a teapot, and you can look at their shadow. Turn the lamp until the shadow is spread out as far as possible. That is the first principal component. Then look for the next best direction, at right angles to it. Often a few of them are enough, because many columns say almost the same. You can draw them, store them, and even calculate back. Bring all columns to the same scale first, and be careful when you give the directions a
             name.""", picture(ONE.directions[0], shadow=True), "a good shadow says almost everything"),
    ]
