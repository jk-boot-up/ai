"""The story of a student who learns by heart, and of a price on wild numbers."""

import numpy as np
from course import bars, flow, step
from curves import fit, predict
from demo import day

TITLE = "Overfitting and Regularisation"
SUBTITLE = "A curve that hits every point can be the worst one. A small price on large numbers keeps it calm."
ABOUT = """
A model that is too simple misses the point. A model that is too flexible learns every little accident by heart, like a student who memorises the answers and fails when the question changes. The first is called underfitting, the other overfitting.

This project bends a curve through twelve temperatures, lets it go wild, and then calms it down with one small idea: large numbers cost something. The same idea, under the name weight decay, is used when the largest language models are trained.
"""
WORDS = [("degree", "how many bends the curve may have"), ("underfitting", "too simple: wrong on known and on new points"), ("overfitting", "too flexible: perfect on known points, bad on new ones"), ("regularisation", "anything that keeps a model from going wild"),
         ("ridge regression", "the loss gets an extra part: a price times the sum of the squared numbers"), ("hyperparameter", "something that you choose and the model does not learn, such as this price")]
CODE = ["powers", "fit", "best_calm", "mistake"]
CASES = [("Time, n points and k numbers", "O(n · k² + k³)", "O(n · k² + k³)", "O(n · k² + k³)"), ("Space", "O(n · k)", "O(n · k)", "O(n · k)"), ("Mistake on new points", "as many bends as the truth has", "too many bends with a good price: nearly as good", "too many bends without a price: useless")]
NOTE = "The mistake can hardly fall below 1.2 degrees, because the thermometer itself is wrong by that much."
MISTAKES = [("Choosing the number of bends by the known points", "There, more bends always look better. Use other points."), ("Putting a price on the start value too", "Then the whole curve is pulled towards zero degrees. The start value is free."), ("Forgetting the scale", "If one column is in metres and another in millimetres, the same price hits them very differently"), ("Taking the largest price to be safe", "Then the curve becomes flat, and has learned nothing")]
USE = ["Few examples and a flexible model", "Nearly always: a small price rarely hurts"]
AVOID = ["Huge amounts of data and a simple model: there is nothing to calm down"]
EXERCISES = [("What happens with an endless price?", "All numbers except the start go to zero, and the curve is a flat line at the average."), ("Why does a curve with 9 bends come so close to 12 points?", "It has 10 numbers to play with. With 11 bends and 12 numbers, it could hit every single point."), ("Which cure needs no price at all?", "More examples: with 500 points, the same 9 bends are harmless.")]
SOURCES = ["Hoerl and Kennard, *Ridge Regression*, 1970."]
HERO = 3
X, Y = day(12, 1)
GRID = np.linspace(-1, 1, 81)


def chart(curves, points=True, new=False):
    lines = []
    for degree, calm, mark, name in curves:
        v = predict(fit(X, Y, degree, calm), GRID)
        lines.append(([(float(a), float(np.clip(b, 5, 32))) for a, b in zip(GRID, v, strict=True)], mark, name))
    dots = [(float(a), float(b), "hi") for a, b in zip(X, Y, strict=True)] if points else []
    if new:
        dots += [(float(a), float(b), "muted") for a, b in zip(*day(60, 2), strict=True)]
    return dict(type="chart", x=(-1, 1), y=(5, 32), xticks=[], xlabel="from morning to night", ylabel="degrees", lines=lines, points=dots)


def steps():
    return [
        step("Twelve measurements of one day", "Twelve temperatures",
             """On one day, somebody looks at a thermometer twelve times. In the morning it is about twelve degrees, later eighteen, and in the evening twenty-four. The thermometer is old, so each reading is a little wrong, by about one degree. Now we want a curve that tells us the temperature at any moment of the day, also between the readings. The question sounds harmless: how much may the curve bend? But the answer decides whether a model has understood something, or only
             remembers.""", chart([]), "twelve readings, each a little wrong"),
        step("More and more bends", "The more it bends, the better?",
             """We begin with a straight line. It cannot bend, and it misses the shape of the day. Now we allow three bends. The curve follows the points nicely, and it is wrong by less than half a degree. With nine bends, it is wrong by only a fifth of a degree on our twelve points. So more is better? Then we take two hundred new readings of the same day. The curve with three bends is wrong by one point four degrees, which is about as good as the old thermometer allows. The one with nine bends is wrong by three
             point six! On known points it was the best, and on new ones it is the worst.""", chart([(1, 0, "muted", "1 bend"), (3, 0, "ok", "3 bends"), (9, 0, "bad", "9 bends")]), "9 bends: close to every point, and wild in between"),
        step("The wild curve has wild numbers", "The student who learns by heart",
             """Think of a student before an exam. One does not learn at all: that is the straight line. One understands how it works: that is the curve with three bends. And one learns every answer by heart, even the printing mistakes. That is the curve with nine bends. It has not only learned the day, it has also learned the mistakes of the thermometer. How can you tell, without new readings? Look inside. The calm curve is made of numbers up to about thirteen. The wild one has numbers above six hundred. To hit every
             little accident, it must pull very hard, up here and down there.""", bars([("3 bends", 13, "ok", "about 13"), ("9 bends", 629, "bad", "about 630")], w=320, title="the largest number inside"), "wild curves need wild numbers"),
        step("Large numbers cost something", "Large numbers cost something",
             """That gives us an idea. If wild curves have large numbers, let us make large numbers expensive. We still want to be close to the points. But for every large number, the curve has to pay a price. Now it thinks twice before it bends. We keep all nine bends, and add only a tiny price. The largest number falls from six hundred to about thirteen. On our twelve points, the curve becomes a little worse. But on new points, it goes from three point six to one point four. It is as good as the curve with three
             bends, and we did not have to know how many bends are right.""", chart([(9, 0, "bad", "no price"), (9, .001, "ok", "a small price")]), "the same nine bends, but calm"),
        step("Large numbers cost something", "Too much is wrong as well",
             """How high should the price be? If it is zero, the curve goes wild. If it is very high, the curve does not dare to do anything. It becomes almost flat, and is wrong by three or four degrees everywhere, on old and new points alike. The best price lies somewhere in between. You will meet this shape again and again, whenever you turn a knob in machine learning: bad on the left, good in the middle, bad on the right.""",
             bars([("no price", 3.6, "bad"), ("0.0001", 1.6, None), ("0.001", 1.4, "ok"), ("0.01", 1.5, None), ("1", 2.5, None), ("10", 3.7, "bad")], w=320, title="mistake on new points, in degrees"), "good in the middle, bad at both ends"),
        step("Choosing the price", "Who chooses the price?",
             """Who tells us the best price? Not the twelve points themselves. They would always say: no price, please, then we are hit best. So we need other points, which the curve has not learned from. We take twelve more readings, try all the prices, and ask which curve fits the new readings best. They choose one thousandth, and that is a good choice. And there is one more cure, the best of all: more examples. With five hundred readings, even nine bends without a price are harmless, because nobody can learn five
             hundred accidents by heart.""", flow(("12 points: learn", "cold"), ("12 others: choose the price", "hi"), ("new ones: the exam", "ok"), box_w=220), "three piles again, as with the apples"),
        step("Large numbers cost something", "What to remember",
             """To sum up. Too simple is bad, because the model misses the shape. Too flexible is bad, because it learns every accident by heart. You notice it when the known points look wonderful, and new points look terrible. Make large numbers expensive, and the model stays calm. Choose the price with examples that it has not learned from. And if you can, get more examples. This balance, between learning too little and learning too much, will follow us through the whole course.""",
             chart([(1, 0, "muted", "too simple"), (9, 0, "bad", "too wild"), (9, .001, "ok", "calm")]), "not too simple, and not too wild"),
    ]
