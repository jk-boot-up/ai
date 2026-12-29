"""The story of a street between two villages."""

from course import bars, flow, step
from demo import ring, villages
from street import Street

TITLE = "Support Vector Machine"
SUBTITLE = "Two villages do not like each other. Lay the widest possible street between them."
ABOUT = """
Many lines can separate two groups. Which one is the best? The one that keeps the largest distance to both sides, because a new house will then most likely still be on its proper side.

The beautiful part: only the few houses at the edge of the street decide where it runs. And if no straight street is possible, the houses are lifted up into another dimension, where it suddenly is.
"""
WORDS = [("margin", "the width of the street"), ("support vector", "a house at the edge of the street, or on it"), ("hinge loss", "what a house costs: nothing if it is far enough away, and more the further it stands on the wrong side"), ("soft margin", "a few houses may stand on the street, for a price"), ("C, or strictness", "how high this price is"), ("lifting", "adding new columns, so that a straight cut becomes possible")]
CODE = ["Street", "lift"]
CASES = [("Time to learn, n houses, k columns, s steps", "O(s · k · n)", "O(s · k · n)", "O(s · k · n)"), ("Time for one answer", "O(k)", "O(k)", "O(k)"), ("Space", "O(k)", "O(k)", "O(n · k) while learning"), ("Quality", "a wide gap between the groups", "a few houses on the street", "groups that are mixed everywhere")]
MISTAKES = [("Columns with different units", "The street is wide in the unit with the large numbers. Bring all to one range first."), ("Being too strict", "One odd house then makes the street very narrow"), ("Reading the distance from the street as a chance", "It is only a distance. Use logistic regression if you need chances.")]
USE = ["Few examples and many columns, with groups that can be separated well"]
AVOID = ["Hundreds of thousands of examples with bent streets: it becomes slow", "When you need honest chances"]
EXERCISES = [("A new house is built far away from the street. Does the street move?", "No. Only houses at the edge count."), ("Two houses stand at (0, 0) and (4, 0). How wide is the widest street, and where is its middle?", "4 wide, and its middle is at 2."), ("Which new column would separate a village from the farms around it?", "The distance from the middle, or its square.")]
SOURCES = ["Boser, Guyon and Vapnik, 1992; Cortes and Vapnik, *Support-Vector Networks*, 1995.", "The villages are made up."]
HERO = 2
X, Y = villages(40, 3)
BEST = Street(strict=100).fit(X, Y)
EDGE = set(BEST.at_the_edge(X, Y).tolist())


def line(w, level=0.0, b=0.0):
    """Where w*x + b = level crosses the picture."""
    pts = []
    for y in (-3, 3):
        pts.append((float((level - b - w[1] * y) / w[0]), y))
    (x1, y1), (x2, y2) = pts
    out = []
    for x, y in ((x1, y1), (x2, y2)):
        if abs(x) > 3.4:
            nx = 3.4 if x > 0 else -3.4
            y = y1 + (nx - x1) * (y2 - y1) / (x2 - x1)
            x = nx
        out.append((round(x, 3), round(y, 3)))
    return out


def houses(only=False):
    return [(float(p[0]), float(p[1]), "new" if i in EDGE and only else "cold" if s < 0 else "hi") for i, (p, s) in enumerate(zip(X, Y, strict=True)) if not only or i in EDGE]


def plan(lines, points=None, **more):
    return dict(type="chart", x=(-3.5, 3.5), y=(-3, 3), points=points if points is not None else houses(), lines=lines, r=5, xticks=[], yticks=[], **more)


def street(points=None):
    w, b = BEST.w, BEST.b
    return plan([(line(w, 0, b), "ok"), (line(w, 1, b), "dim"), (line(w, -1, b), "dim")], points)


def steps():
    r, z = ring(100, 1)
    farms = [(float(p[0]), float(p[1]), "cold" if s < 0 else "hi") for p, s in zip(r, z, strict=True)]
    high = [(float((p**2).sum() ** .5), float((p**2).sum()), "cold" if s < 0 else "hi") for p, s in zip(r, z, strict=True)]
    return [
        step("Two villages", "Two villages",
             """There are two villages, one in the west and one in the east. The people there do not like each other very much. So the council has decided to build a street between them. Whoever lives on the left belongs to the western village, and whoever lives on the right to the eastern one. When a new house is built later, a look at the street is enough to say where it belongs. You are the road builder. There are twenty houses on each side, and a gap in between. Where do you lay the
             street?""", plan([]), "twenty houses on each side"),
        step("Many lines would do", "Many lines would do",
             """There is not only one solution. You can draw a steep line, a slanted one, or a rather flat one. All three separate the villages without a single mistake. So are they equally good? Look closer: the flat line passes a house at a distance of only fourteen metres. If somebody builds a new house right beside that one, it may already be on the wrong side. The slanted line keeps thirty-five metres away from every house. A good border does not run close past anybody's
             door.""", plan([(line((1, .3)), "bad"), (line((1, 1)), "ok"), (line((.7, 1)), "bad")]), "all three are right, but not equally good"),
        step("The widest street", "The widest street",
             """So we do not look for a line, but for a street, and it should be as wide as possible. Its edges move outwards until they touch the first houses. The computer turns it and moves it, step by step, just like walking downhill. In the end, the street is one hundred and sixteen metres wide. The nearest houses are fifty-eight metres away from the middle, on both sides. That is much better than each of our three lines. If a new house is built a little further out than all the others, it is still on the right
             side.""", street(), "as far as possible from both sides"),
        step("Only a few houses decide", "Only a few houses decide",
             """Now comes the surprise. Of the forty houses, only three stand at the edge of the street. We tear down all the others, thirty-seven houses, and calculate again. The street stays exactly where it was! So the houses far behind do not matter at all. The three at the edge hold the street, like posts. In mathematics they are called support vectors, and that is where the name comes from: support vector machine. For new houses, you only need to remember these
             few.""", street(houses(only=True)), "three houses hold the street"),
        step("One house too close", "Somebody builds in the wrong place",
             """One day, somebody from the western village builds a house right in the gap. What now? If we are very strict, and no house may stand on the street, it has to squeeze through a narrow gap: only thirty-two metres. The whole street is bent to one side because of one stubborn person. If we are a bit more relaxed, two houses may stand on the street, for a price. Then it stays wide, with one hundred and twenty-six metres. How strict should you be? That is a setting, and you find it with exams, as
             always.""", bars([("very strict", 32, "bad", "32 metres"), ("more relaxed", 126, "ok", "126 metres")], w=300), "one stubborn house should not decide everything"),
        step("A village inside a ring", "A village inside a ring",
             """And what if one group lies all around the other? A village in the middle, and farms in a circle around it. Here every straight street fails. The best one is right for only seventy-six percent. So what do we do?""", plan([], farms), "no straight street is possible"),
        step("A village inside a ring", "Lift it up",
             """We use a trick. Imagine that the map is a cloth. We lift each house up, and the further it is from the middle, the higher it goes. Now the village lies down in the valley, and all the farms are up on a high plateau. And suddenly it is easy. We lay a flat board between them: below is the village, above are the farms. Every single house is on the right side. We have not bent the street. We have looked at the villages from
             another side.""", dict(type="chart", x=(0, 2.8), y=(0, 7), xlabel="distance from the middle", ylabel="height", r=5, points=high, lines=[([(0, 1.9), (2.8, 1.9)], "ok")]), "the village below, the farms above"),
        step("The widest street", "What to remember",
             """To sum up. Do not take just any line between two groups, take the widest street. Only the few houses at its edge decide where it runs, and all others could be missing. Be a little relaxed, so that one stubborn house does not spoil everything. And if no straight street is possible, add a new number to each point, and lift it up. There, a straight cut is often enough. This idea, that things become simple if you look at them in the right space, will come back in every neural
             network.""", flow(("two groups", "cold"), ("the widest street", "hi"), ("held by a few houses", "ok"), box_w=180), "wide, relaxed, and held by a few"),
    ]
