"""The story of the same weather in honest and in misleading pictures."""

from course import bars, group, step
from demo import DEGREES, JULY, MONTHS

TITLE = "Charts"
SUBTITLE = "The same numbers as a line, as bars and as a histogram, and how a picture can mislead without one wrong number."
ABOUT = """
People do not read tables; they look at pictures. A good chart answers a question in a second. A bad one answers it wrongly, even when every number in
it is right. This project chooses the right chart for three questions about the weather, and then shows the most common trick: cutting off the axis.

The charts are drawn with Matplotlib. In all later chapters, a chart is the first way to see whether a model is learning.
"""
WORDS = [("axis", "the ruler beside a chart, with its numbers and its unit"), ("line chart", "for something that changes over time"), ("bar chart", "to compare a few things"),
         ("histogram", "how often values fall into each of several boxes"), ("scatter plot", "one dot for each pair of values, to see whether they belong together")]
CODE = ["exaggeration", "histogram", "save_line"]
CASES = [("What the reader sees", "axis from zero, clear title: the truth in a second", "right numbers, no unit: the reader has to guess", "axis cut off: a small difference looks huge"),
         ("Time to draw n points", "O(n)", "O(n)", "O(n), and with millions of points nothing can be seen any more: count them in boxes first"), ("Space", "O(number of boxes)", "O(n)", "O(n)")]
MISTAKES = [("A bar chart whose axis does not begin at zero", "Bars are read by their length, so always begin at zero. A line may begin elsewhere, if the axis says so clearly."),
            ("No unit on the axis", "Write what is measured, and in what"), ("Showing only an average", "Look at the histogram first"), ("Ten colours and a shadow", "One message, one colour that stands out")]
USE = ["Before every analysis, to see what the data looks like", "After every training, to see how it went"]
AVOID = ["One or two numbers: a sentence is better"]
EXERCISES = [("Which chart would you choose for the size and the price of a hundred flats?", "A scatter plot: one dot for each flat. The next chapters begin with exactly this picture."),
             ("The axis begins at 149. How large does the difference between 150 and 156 look?", "The bars are 1 and 7 long, so one looks seven times as long as the other."),
             ("What happens to the histogram with very narrow boxes?", "Almost every box has one value or none, and the shape disappears. With very wide boxes it disappears too.")]
SOURCES = ["Huff, *How to Lie with Statistics*, 1954.", "The numbers are made up for this project."]


def rain(start, title):
    return dict(type="bars", items=[("Northtown", 150 - start, None, "150"), ("Southtown", 156 - start, "hi", "156")], w=300, top=156 - start, title=title)


def steps():
    line = [(i, d) for i, d in enumerate(DEGREES)]
    year = dict(type="chart", x=(0, 11), y=(-5, 25), lines=[(line, "cold")], points=[(6, 21, "hi", "July, 21")], xticks=[(i, m) for i, m in enumerate(MONTHS)], ylabel="degrees")
    return [
        step("Twelve numbers in a row", "Numbers hide their message",
             """Listen to these numbers: minus one, one, five, nine, fourteen, eighteen, twenty-one, twenty, sixteen, ten, five, one. They are the average temperatures of
             twelve months. Did you see the summer in them? Probably not, or only with some effort. Our eyes are far better with shapes than with rows of numbers. So
             the question of this project is: which picture tells the truth about the numbers, quickly and honestly?""",
             dict(type="array", cells=[str(d) for d in DEGREES], index=False, title="average temperature of each month"), "twelve numbers, and their message is hidden"),
        step("A line for something that changes", "A line for something that changes",
             """First question: how does the temperature change during the year? For anything that changes over time we draw a line. Time goes from left to right, and
             the temperature goes up and down. Now the story is clear in one second. The line begins just below zero in January, climbs like a hill until July, where it
             reaches twenty-one degrees, and falls again until December. A line tells the eye that the points belong together, one after the other. That is why you
             use it for time, and not for things without an order, like the names of towns.""", year, "a hill with its top in July"),
        step("Bars to compare a few things", "Bars to compare",
             """Next question: which town has more rain? Northtown has one hundred and fifty rainy days in a year, and Southtown has one hundred and fifty-six. To compare a
             few things, we draw bars. The longer the bar, the larger the number. Drawn honestly, the two bars are almost equally long, because six days more is only four
             percent. The right conclusion is: there is hardly any difference. A little boring, but true.""", rain(0, "the axis begins at zero"), "almost the same: 150 and 156 days"),
        step("The same bars, made to mislead", "The oldest trick",
             """Now comes the oldest trick in the world. We change nothing about the numbers. We only let the ruler beside the bars begin at one hundred and forty-five in place of
             zero. So we cut off the lower part of both bars. What is left is a piece of five for Northtown, and a piece of eleven for Southtown. Suddenly one bar looks more than
             twice as long as the other, and everybody believes that it always rains in Southtown. Yet every number is still right! So remember: bars must begin at zero.
             And whenever a chart surprises you, first look where its ruler begins.""", group(rain(0, "from zero"), rain(145, "from 145")), "the same numbers, a very different message"),
        step("A histogram for many values of one kind", "Many values of one kind",
             """Last question: what were the days of July like? We have eighteen measurements. We could give the average, which is about twenty-one degrees. But an average hides a lot.
             So we take five boxes. The first box is for fourteen to seventeen degrees, the next one for eighteen to twenty-one, and so on. We put every day into its box, and count.
             Ten days fall into the second box, so most days were pleasant. And far away from all others there is one single day in the last box, with thirty-three degrees. Such
             a picture is called a histogram. It shows the shape of the data, and the odd values that an average keeps to itself.""",
             bars([("14 to 17", 2, None), ("18 to 21", 10, "ok"), ("22 to 25", 4, None), ("26 to 29", 1, None), ("30 to 33", 1, "bad")], w=340, title=f"{len(JULY)} days in five boxes"), "most days are mild, one is not"),
        step("Real charts, as files", "What to remember",
             """To sum up. Ask first which question the picture has to answer. For something that changes over time, take a line. To compare a few things, take bars, and let them begin at
             zero. For many values of one kind, take a histogram. Give every chart a title that says its message, and name what is measured and in which unit. And always draw
             your data before you calculate with it. Many mistakes that stay hidden in a table jump out of a picture.""",
             dict(type="flow", steps=["changes: a line", "compare: bars", ("many values: a histogram", "ok")], box_w=250), "one question, one kind of chart"),
    ]
