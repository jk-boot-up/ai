"""The story of twenty flats and a ruler."""

import random

from course import bars, step
from demo import flats
from line import downhill, exact

TITLE = "Linear Regression"
SUBTITLE = "What is a fair price for a flat? Draw a straight line through twenty others, and read it off."
ABOUT = """
Linear regression draws a straight line through points, so that the line is as close to all of them as possible. It is the oldest method of machine learning, more than two hundred years old, and still one of the most useful.

It is also the smallest neural network there is: one number to multiply with, one number to add. Everything that you see here, the loss, the slope and the steps downhill, comes back in the largest models.
"""
WORDS = [("weight, or slope", "how much the price grows for one more square metre"), ("bias, or intercept", "the start of the line"), ("residual", "how far a point lies above or below the line"), ("mean squared error", "square all these distances, and take the average"), ("R squared", "the share of the differences that the line explains"),
         ("outlier", "a point that is far away from all others")]
CODE = ["Line", "loss", "exact", "downhill"]
CASES = [("Time, exact, n points", "O(n)", "O(n)", "O(n)"), ("Time, downhill, s steps", "O(n)", "O(s · n)", "O(s · n), or it runs away if the rate is too large"), ("Space", "O(1)", "O(1)", "O(n)"), ("Quality", "the points lie along a line: excellent", "a useful first guess", "a bent relation, or one palace: misleading")]
MISTAKES = [("Reading the line where there are no points", "A flat with 0 square metres does not cost 73 thousand. Stay between the smallest and the largest flat."), ("Not looking at the points first", "Always draw them. One palace can spoil everything."), ("Walking downhill with sizes like 100 and start values like 1", "Bring the numbers to one scale first, or the walk zigzags"), ("Believing that the size causes the whole price", "The line shows what goes together. It does not prove a cause.")]
USE = ["A number has to be predicted, and more of one thing means more of the other", "When people want to understand the answer"]
AVOID = ["Clearly bent relations, unless you give the model bent columns too"]
EXERCISES = [("What does the best line say about 100 square metres?", "2.61 · 100 + 73 = 334 thousand."), ("Why are the mistakes squared, and not just added?", "Mistakes above and below would cancel out. Squares also punish large mistakes more."), ("How could you make the line care less about the palace?", "Use the plain size of the mistakes in place of their squares, or leave out what is clearly not a normal flat.")]
SOURCES = ["Legendre, 1805, and Gauss, 1809, both on the method of least squares.", "The flats are made up."]
HERO = 2
SIZES, PRICES = flats(20, random.Random(4))
BEST = exact(SIZES, PRICES)


def chart(lines=(), sticks=False, extra=(), marks=None, y=(80, 460)):
    segs = [(x, p, x, BEST.price(x), "bad") for x, p in zip(SIZES, PRICES, strict=True)] if sticks else []
    return dict(type="chart", x=(20, 130), y=y, xlabel="square metres", ylabel="price in thousands", segments=segs, lines=[([(20, line.price(20)), (130, line.price(130))], m, t) for line, m, t in lines], points=[*((x, p, marks) for x, p in zip(SIZES, PRICES, strict=True)), *extra])


def steps():
    walk = downhill(SIZES, PRICES)
    return [
        step("Twenty flats", "What is a fair price?",
             """You are looking for a flat. One with seventy-five square metres is on offer, and you want to know what a fair price would be. So you collect twenty other flats, with their size and their price. One has sixty square metres and costs two hundred and sixteen thousand. Another has eighty, and costs two hundred and eighty-six. Imagine a sheet of paper. To the right goes the size, and upwards goes the price. Each flat becomes a dot. The dots are scattered, but they clearly climb: the larger the flat, the
             higher the price. Could you lay a ruler through this cloud?""", chart(), "each dot is one flat"),
        step("How wrong is a line", "How wrong is a line?",
             """You can lay a ruler in many ways. Which one is best? We need a number that says how wrong a line is. For each flat, measure how far the dot lies above or below the line. Then square each of these distances, and take the average. Why square? Then a dot above and a dot below cannot cancel out, and a large mistake counts far more than a small one. This average is the loss. A flat line, which always says two hundred and fifty, has a loss of almost four thousand. A climbing line with three
             thousand for each square metre has about seven hundred.""", chart([(BEST, "ok", "")], sticks=True), "the distance from each dot to the line"),
        step("The best line", "The best line",
             """For a straight line, there is a direct way to the best one. You do not have to search. You look at two things: how size and price move together, and how much the size itself varies. Divide one by the other, and you have the slope. For our flats, each square metre more costs two point six thousand more, and the line starts at seventy-three. No other line in the world has a smaller loss for these dots. It is usually wrong by about twenty-three thousand, and it explains eighty-five percent of the differences
             in price. The rest is the kitchen, the view, or the neighbours.""", chart([(BEST, "ok", "2.61 for each square metre")]), "no other line is closer to the dots"),
        step("The same line, found downhill", "The same line, found downhill",
             """There is another way, and you already know it: walking downhill. We begin with a line that says zero for every flat. Its loss is enormous. We feel the slope of the loss, in two directions: what if the line were steeper, and what if it were higher? Then we take a small step. After three steps, the line already climbs. After ten, it is close. After thirty, it is the same as the exact one. So why do we need this, if there is a direct way? Because the direct way only exists for straight lines. For everything that
             comes later, walking downhill is all we have.""", chart([(walk[1], "muted", "1 step"), (walk[3], "cold", "3"), (walk[10], "hi", "10"), (walk[200], "ok", "200")], y=(0, 460)), "the line climbs towards the dots, step by step"),
        step("A fair price", "Ask the line",
             """Now to your flat with seventy-five square metres. Go up to the line, and read off the price: about two hundred and seventy thousand. If somebody asks for three hundred and fifty, you may ask why. But be careful. What does the line say about a flat with zero square metres? Seventy-three thousand, for nothing at all! That is nonsense. The line knows only flats between thirty and one hundred and twenty square metres. Outside of that, it just keeps going, very sure of itself, and wrong. All models do that, even the
             largest.""", chart([(BEST, "ok", "")], extra=[(75, BEST.price(75), "hi", "75 m²: 269")]), "between the smallest and the largest flat, the line can be trusted"),
        step("One palace", "One palace spoils everything",
             """Finally, somebody adds one more flat to the list: a palace for two million. What happens to the line? It is pulled up like a rope. Each square metre now seems to cost nine thousand in place of two point six, and your little flat would be worth four hundred and six thousand. One single dot has ruined everything. Why? Because we square the mistakes, and the palace makes a giant one. The line does all it can to make that one smaller. So before you calculate anything, draw the dots, and look
             at them.""", bars([("without the palace", 269, "ok", "269"), ("with the palace", 406, "bad", "406")], w=320, title="75 square metres, in thousands"), "one flat has changed the price of all others"),
        step("The best line", "What to remember",
             """To sum up. Draw what you know as dots, and lay a line through them. The loss is the average of the squared distances, and the best line has the smallest loss. For a straight line, you can work it out directly, or you can walk downhill. The line has only two numbers: how steep it is, and where it starts. Trust it only where you have seen examples. And draw the dots first, because one palace can spoil it all. With these two numbers, you have built your first model that learns.""",
             chart([(BEST, "ok", "")]), "two numbers that were learned from examples"),
    ]
