"""The story of a post office that wants to store its digits in less space."""

from course import bars, flow, group, step
from shadow import digits, rebuilt

TITLE = "Principal Components with scikit-learn"
SUBTITLE = "A handwritten digit has 64 points. Twenty numbers are enough to read it, and noise is washed off as well."
ABOUT = """
Handwritten digits have 64 points each. But neighbouring points mostly say the same, and the corners are always white. So there is a lot of repetition in there.

With the library, this project makes the digits three times smaller, draws a map of them, reads them from their shadow, and cleans dirty ones.
"""
WORDS = [("explained variance", "which part of all differences a direction shows"), ("reconstruction", "calculating back from few numbers to all points"), ("`n_components`", "how many directions are kept; a number below 1 means a share"), ("denoising", "removing noise by keeping only the strong directions")]
CODE = ["needed", "rebuilt", "reading", "cleaned"]
CASES = [("Time, n rows, k columns, d kept", "O(n · k · d) with the quick random method", "O(n · k²)", "O(n · k² + k³) for all directions"), ("Space", "O(k · d)", "O(n · k)", "O(n · k + k²)"), ("Quality", "neighbouring points that repeat each other", "a third of the numbers is enough", "pure noise: nothing can be left out")]
MISTAKES = [("Learning the directions from all data before the exam", "Put them into the pipeline, so that they are learned inside each exam"), ("Keeping a fixed number out of habit", "Look at the curve, or say which share you need"), ("Thinking that it is always better", "It throws away what differs little. Sometimes exactly that is the answer.")]
USE = ["Before methods that suffer from many columns, such as nearest neighbours", "A first map of unknown data"]
AVOID = ["When each column must keep its own name for an explanation"]
EXERCISES = [("How much space do 20 numbers need, compared with 64?", "Less than a third, plus one table with the 20 directions for all digits together."), ("Why are three points of no use at all?", "They are white in every single digit."), ("Why does cleaning work?", "Noise goes in all 64 directions equally. By keeping only 15, most of it is thrown away.")]
SOURCES = ["The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 2


def picture(X, i, title):
    return dict(type="heat", rows=[[round(float(max(v, 0)), 1) for v in r] for r in X[i].reshape(8, 8)], text=False, cell=20, title=title)


def steps():
    X, _ = digits()
    few = group(*[picture(rebuilt(X, k), 0, t) for k, t in ((2, "2 numbers"), (10, "10"), (20, "20"))], picture(X, 0, "all 64"))
    return [
        step("Digits with 64 numbers", "Too many numbers",
             """The post office is back, with its handwritten digits. Each one is a small picture with sixty-four points. The archive grows and grows, and the boss asks: do we really need sixty-four numbers for one digit? Look closely. The corners are nearly always white. Three points are white in every single digit, so we could leave them out at once. And if one point is black, its neighbour is mostly dark, too. So the numbers repeat each other, like somebody who tells the same story again and
             again.""", picture(X, 0, "a zero with 64 points"), "neighbouring points say almost the same"),
        step("How many numbers are enough", "How many are enough?",
             """We let the library look for the best directions. With only five numbers, we already keep half of all the differences between the digits. With thirteen, it is eighty percent. With twenty-one, ninety. So the first numbers bring a lot, and the later ones less and less. That is typical. You can simply tell the library: keep ninety percent. Then it finds out by itself how many numbers that takes.""",
             dict(type="chart", x=(0, 32), y=(40, 100), xlabel="numbers kept", ylabel="percent of the differences", r=6, lines=[([(5, 50), (13, 80), (21, 90), (29, 95)], "ok")], points=[(5, 50, "hi"), (13, 80, "hi"), (21, 90, "ok"), (29, 95, "ok")]), "the first numbers bring the most"),
        step("A digit from a few numbers", "Back to the picture",
             """And what does a digit look like if we calculate it back? With two numbers, there is only a blurred spot. With ten, you can guess that it is a zero. With twenty, you recognise it at once, although each point is still a little wrong. So a digit is no longer stored as a list of points, but as a recipe. Take the average digit, add a bit of this pattern, and take away a bit of that one. The patterns are stored only once, for all digits
             together.""", few, "a recipe in place of a picture"),
        step("Reading digits from their shadow", "Can you still read it?",
             """The most important question is: can the machine still read the shadow? With all sixty-four numbers, it reads ninety-three percent correctly. With twenty numbers, it is ninety-two. We have thrown away two thirds, and lost only one percent. Even with ten, it is still eighty-nine. With two numbers, it is only fifty-eight. That is not enough for letters, but remember that guessing would give ten percent. So two numbers already tell a lot about a
             digit.""", bars([("2 numbers", 58, "bad", "58%"), ("10 numbers", 89, "hi", "89%"), ("20 numbers", 92, "ok", "92%"), ("all 64", 93, "ok", "93%")], w=310, top=100, title="read correctly"), "a third of the numbers is enough"),
        step("A map of the digits", "A map of the digits",
             """Two numbers have one great advantage: you can draw them. Then you get a map of all the digits. The zeros live at the bottom, and the ones at the top. The fours are far to the right, and the sixes lie between the fours and the zeros. Digits that look similar are neighbours. Nobody told the computer which digit is which. It only looked for the directions in which they differ most. Whenever you get a table that you do not know yet, draw such a map first. You will see at once whether there are
             groups.""", dict(type="chart", x=(-5, 30), y=(-26, 18), r=9, xticks=[], yticks=[], points=[(2, -21, "cold", "the 0s"), (5, 13, "hi", "the 1s"), (22, 1, "ok", "the 4s"), (16, -12, "new", "the 6s")]), "similar digits are neighbours"),
        step("Washing off the noise", "Washing off the noise",
             """Finally, a useful side effect. Some letters are dirty, and the scanner has added grey spots everywhere. Now each point is wrong by four steps on average. We squeeze the digit through fifteen numbers, and calculate it back. Then it is wrong by only two point six. Why? The fifteen patterns only know what digits look like. They have no pattern for random spots, so most of the dirt does not get through. It is like a sieve that only lets digits
             pass.""", bars([("dirty", 4.0, "bad", "4.0"), ("after the sieve", 2.6, "ok", "2.6")], w=310, title="how wrong each point is"), "a sieve that only lets digits pass"),
        step("How many numbers are enough", "What to remember",
             """To sum up. Pictures and long tables often repeat themselves. With principal components, you keep only the directions in which things really differ. For the digits, twenty numbers do nearly the same as sixty-four. With two numbers, you can draw a map, and see who is similar to whom. And if you squeeze data through a few directions, noise is left behind. This idea, to press things through a narrow place, will come back in neural
             networks.""", flow(("64 points", "cold"), ("20 numbers", "hi"), ("almost the same digit", "ok"), box_w=175), "press it through a narrow place"),
    ]
