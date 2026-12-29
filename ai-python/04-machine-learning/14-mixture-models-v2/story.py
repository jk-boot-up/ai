"""The story of a ranger and a geyser."""

from course import bars, flow, step
from mixture import geyser, mixture, stripes

TITLE = "Mixture Models with scikit-learn"
SUBTITLE = "When will the geyser erupt again? Two clouds in a notebook know the answer."
ABOUT = """
With the library, the bells become clouds in two or more dimensions. They may be long and slanted, which k-means cannot do.

The project also answers two questions that come up in every such task. How many clouds are there really? And how do I notice that something fits into none of them?
"""
WORDS = [("Gaussian mixture", "a mixture of bell-shaped clouds"), ("covariance", "the shape of a cloud: how wide, how long, and how slanted"), ("BIC", "how badly the model fits, plus a price for each number that it needs; lower is better"), ("density", "how likely values like this one are")]
CODE = ["mixture", "best_number", "compare", "strange"]
CASES = [("Time, n values, k clouds, d columns, r rounds", "O(n · k · d²)", "O(n · k · d² · r)", "plus O(k · d³) in each round"), ("Space", "O(n · k)", "O(n · k + k · d²)", "many columns: d² numbers for each cloud"), ("Quality", "clouds that are really shaped like bells", "slanted and overlapping ones", "too few examples for the shape of the clouds")]
MISTAKES = [("Taking the number of clouds that fits best", "More clouds always fit better. Let each one pay, as the BIC does."), ("Hundreds of columns", "The shape of a cloud then has tens of thousands of numbers. Use simpler shapes (`covariance_type`)."), ("Taking strange for wrong", "Strange means: look at it")]
USE = ["Slanted and overlapping groups", "Noticing values that do not fit"]
AVOID = ["Rings and other bent shapes"]
EXERCISES = [("The geyser has erupted for only two minutes. How long do you wait?", "About 55 minutes."), ("Two minutes, and then 90 minutes of waiting. Both numbers are normal by themselves. Why is this strange?", "They never come together. Only a model that looks at both notices it."), ("Why does the BIC rise again after two clouds?", "The third cloud hardly explains anything new, but it has its price.")]
SOURCES = ["The geyser is made up, but it follows the famous notebook about Old Faithful: Azzalini and Bowman, 1990.", "Schwarz, *Estimating the Dimension of a Model*, 1978, for the BIC."]
HERO = 2
X = geyser()[0]


def cloud(coloured=False, extra=()):
    model = mixture(X, 2)
    k = model.predict(X) == model.means_[:, 0].argmax()
    pts = [(float(a), float(b), ("cold" if g else "hi") if coloured else None) for (a, b), g in zip(X, k, strict=True)]
    return dict(type="chart", x=(1, 6), y=(35, 105), xlabel="minutes that it lasts", ylabel="minutes to wait", r=3.5, points=[*pts, *extra])


def steps():
    S, _ = stripes()
    which = mixture(S, 3).predict(S)
    return [
        step("The geyser", "The next eruption",
             """In a national park, there is a geyser. Every hour or so, it shoots hot water into the air. Visitors keep asking the ranger: how long do we still have to wait? She has a notebook with four hundred eruptions. For each, she has written down how long it lasted, and how long it took until the next one. Once it was less than two minutes, and then forty-eight minutes of waiting. Another time, more than four minutes, and then seventy. If you draw it, you notice something. The dots do not form one cloud, but
             two.""", cloud(), "four hundred eruptions"),
        step("How many kinds of eruption", "How many clouds?",
             """Are there really two, or do we only imagine it? We let the library try from one to six clouds. More clouds always fit a little better, that is not an art. So each cloud has to pay a price for the numbers that it needs. Now two clouds are the cheapest. The third one brings almost nothing new, but has to pay all the same. This is an old and wise rule: take the simplest explanation that is good enough.""",
             bars([("1 cloud", 3751, "bad", "3,751"), ("2 clouds", 3306, "ok", "3,306"), ("3 clouds", 3331, None, "3,331"), ("4 clouds", 3362, None, "3,362"), ("5 clouds", 3393, None, "3,393")], w=280, title="misfit plus price: lower is better"), "two clouds are the cheapest"),
        step("The two kinds", "Short and long",
             """The two kinds are quickly described. Forty-two percent are short eruptions. They last two minutes, and then you wait fifty-five. Fifty-eight percent are long ones. They last more than four minutes, and then you wait eighty-one. After a long eruption, the geyser is empty, and needs more time to fill up again. So the ranger only has to look at her watch during an eruption. Then she can tell the visitors when to come back. The average of all waiting times would have been wrong nearly every
             time.""", cloud(True), "after a long eruption, the wait is longer"),
        step("Slanted clouds", "Clouds may be slanted",
             """What can this do that k-means cannot? Think of three long clouds, lying side by side like slanted sausages. k-means only knows round groups, and cuts right across them. It gets zero point one two, which is almost pure chance. The mixture model learns the shape of each cloud: how long, how wide, and how slanted. It gets zero point nine three. It pays for that with more numbers, and with more work. For round groups that are far apart, k-means is
             enough.""", dict(type="chart", x=(-7, 7), y=(-7, 13), xticks=[], yticks=[], r=3, points=[(float(a), float(b), ("cold", "hi", "ok")[g]) for (a, b), g in zip(S, which, strict=True)]), "three slanted clouds, found by the mixture"),
        step("Something is strange", "Something is strange",
             """And now the best part. The model knows how likely every eruption is. So it also notices when something is strange. More than four minutes, and then eighty-two of waiting: normal. But only two minutes, and then ninety of waiting? Two minutes are nothing special, and ninety minutes are not, either. It is just that they never come together! Whoever looks at each number by itself does not notice it. The model does. Perhaps something has changed under the ground, or the ranger has dozed
             off.""", cloud(True, [(2.0, 90, "bad", "strange"), (4.4, 82, "ok", "normal"), (3.1, 67, "bad", "strange")]), "two normal numbers can be strange together"),
        step("The two kinds", "What to remember",
             """To sum up. A mixture model describes data by several clouds, which may be long and slanted. It learns their shape by going back and forth. How many clouds are there? Let each one pay for its numbers, and take the cheapest. Afterwards you know the kinds, you can calculate with their doubts, and you notice values that fit nowhere. The ranger now needs only one look at her watch. And you have learned that the average of two kinds often describes neither of
             them.""", flow(("a notebook", "cold"), ("two clouds", "hi"), ("a good answer", "ok"), box_w=160), "two kinds, not one average"),
    ]
