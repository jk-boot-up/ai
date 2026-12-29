"""The story of a payment that does not fit."""

from course import bars, flow, step
from demo import payments

TITLE = "Anomaly Detection"
SUBTITLE = "Which payment on this card was not yours? The odd one is quickly alone."
ABOUT = """
Nobody can show a computer all the ways in which a card can be stolen. But it can learn what is usual, and then notice what is not.

Two ideas lead there. Measure how far away something is from the usual, with a measure that is not fooled by the odd one itself. Or cut the data at random places, and count how quickly a point is alone.
"""
WORDS = [("anomaly, or outlier", "something that does not fit with the rest"), ("median", "the value in the middle of a sorted row"), ("MAD", "the usual distance from the median"), ("masking", "a crazy value makes the average crazy as well, and so hides itself"), ("isolation forest", "many random cuts; whoever is alone after a few cuts is odd")]
CODE = ["usual", "how_odd", "cuts_until_alone", "Isolation"]
CASES = [("Time for the usual, n values", "O(n log n)", "O(n log n)", "O(n log n)"), ("Time for one point, r rounds, samples of s", "O(r): alone at once", "O(r · s)", "O(r · s · log s)"), ("Space", "O(s)", "O(r · s)", "O(r · s)"), ("Quality", "single points far outside", "odd combinations", "many odd ones close together: they look like a group of their own")]
MISTAKES = [("Average and standard deviation", "The crazy value makes both of them larger. Median and usual distance stay calm."), ("Looking at each column by itself", "Sometimes only the combination is odd"), ("Taking every odd thing for a theft", "Odd means: have a look. A holiday is odd as well.")]
USE = ["When the bad cases are rare, and always different", "Checking sensors, payments or typing mistakes"]
AVOID = ["When you have many known bad cases: then learn from them directly"]
EXERCISES = [("The values are 1, 2, 3, 4 and 100. What are the median and the usual distance?", "3 and 1."), ("Why is a cut more likely to separate a far point?", "Between it and the others there is a lot of empty space, and a random cut mostly falls there."), ("You stop everything above 0.5. How many honest payments are stopped?", "65 of 200. Nobody would keep such a card.")]
SOURCES = ["Liu, Ting and Zhou, *Isolation Forest*, 2008.", "The payments are made up."]
HERO = 4
X = payments()


def day(extra=(), segments=()):
    return dict(type="chart", x=(0, 24), y=(0, 110), xlabel="hour", ylabel="amount", xticks=[(h, str(h)) for h in (0, 6, 12, 18, 24)], r=4, points=[*((float(h), float(a), "cold" if a < 30 and h < 16 else "hi") for h, a in X), *extra], segments=list(segments))


def steps():
    return [
        step("Eight payments for lunch", "Something is wrong here",
             """You look through the payments on your card. Eleven fifty for lunch, twelve, nine eighty, thirteen twenty, and so on. And then: nine hundred and fifty! You stop at once. Nobody has ever explained to you what a theft looks like. You simply know what is usual for you, and this is not. Could a computer do that, too? It cannot learn from examples of theft, because there are hardly any, and each one is different. But it can learn what is
             normal.""", bars([("lunch", 11.5, "ok", "11.50"), ("lunch", 12, "ok", "12.00"), ("lunch", 9.8, "ok", "9.80"), ("lunch", 13.2, "ok", "13.20"), ("what is this?", 950, "bad", "950.00")], w=300), "you know at once that this is not usual"),
        step("The crazy one hides itself", "The crazy one hides itself",
             """The first idea: calculate the average, and look for whatever is far away from it. But look what happens. The nine hundred and fifty pulls the average up to one hundred and twenty-nine. And it makes the usual spread huge. Suddenly it seems to be only a little unusual itself. The thief has hidden behind his own theft! So we take the median, the value in the middle of the row. It stays at about twelve, no matter how crazy the largest value is. Measured like that, the payment is five hundred and fifty times further away than
             usual.""", bars([("with the average", 2.6, "bad", "2.6 away"), ("with the median", 550, "ok", "550 away")], w=290), "the median cannot be fooled"),
        step("Two hundred payments", "Two habits",
             """Now it gets more difficult. Here are two hundred payments, with the hour and the amount. You can recognise two habits: small amounts at noon, for lunch, and larger ones in the evening, for shopping. If we look at each number by itself, we get nonsense. A shopping trip for sixty in the evening is called odd, because most payments are small. But it is completely ordinary. We must not look at the hour alone, or at the amount alone. We must look at both
             together.""", day(), "lunch at noon, shopping in the evening"),
        step("How quickly is it alone", "Cut until it is alone",
             """Here is a wonderful idea. Take a big pair of scissors, and cut the map at some random place. Throw away the half in which your point does not lie. Cut again, and again. How many cuts does it take until your point is alone? If it lies in the middle of a crowd, it takes many cuts. If it stands far outside, it is alone after two or three. Of course, a single try is pure luck. So we do it a hundred times, and take the average. Whoever is quickly alone is
             odd.""", day([(3.0, 100, "bad", "alone")], [(6.5, 0, 6.5, 110, "bad"), (0, 88, 6.5, 88, "bad")]), "two cuts, and it is alone"),
        step("How quickly is it alone", "The odd combination",
             """We make a mark out of it. Close to one means very odd, and well below a half means ordinary. Twelve at noon gets zero point four. The sixty in the evening is ordinary as well. But the same sixty at noon gets zero point six six. The amount is fine, and so is the hour, only the combination is odd. Fifteen at three o'clock at night is odd, too. And nine hundred at night gets zero point eight eight. Here the bank should call you.""",
             bars([("12 at noon", .40, "ok", "0.40"), ("60 in the evening", .48, "ok", "0.48"), ("60 at noon", .66, "hi", "0.66"), ("15 at night", .73, "bad", "0.73"), ("900 at night", .88, "bad", "0.88")], w=290, top=1), "the combination makes it odd"),
        step("Where to draw the line", "Where do you draw the line?",
             """From which mark on should the bank stop a payment? If the line is at a half, it stops sixty-five of two hundred honest payments. You would throw the card away! At zero point six, it is still ten. At zero point six five, only two. But then a careful thief gets through sometimes. It is the same question as with the smoke alarm. Every line costs something, either false alarms or missed thefts. Which of them is worse is not for the computer to
             decide.""", bars([("line at 0.50", 65, "bad", "65 stopped"), ("line at 0.55", 27, "bad", "27 stopped"), ("line at 0.60", 10, "hi", "10 stopped"), ("line at 0.65", 2, "ok", "2 stopped")], w=290, title="honest payments, of 200"), "strict or relaxed: both have a price"),
        step("How quickly is it alone", "What to remember",
             """To sum up. For rare and always different things, you do not learn the bad, you learn the usual. Take the median and not the average, or the odd one will hide itself. Look at all the numbers together, because sometimes only the combination is odd. Cut the data at random places, and count: whoever is quickly alone does not fit in. And remember that odd does not mean wrong. It only means: have a look at this one.""",
             flow(("cut at random", "cold"), ("quickly alone?", "hi"), ("have a look", "ok"), box_w=160), "whoever is quickly alone is odd"),
    ]
