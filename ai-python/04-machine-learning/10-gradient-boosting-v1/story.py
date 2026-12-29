"""The story of a bicycle rental and a team of modest helpers."""

from course import bars, flow, step

TITLE = "Gradient Boosting"
SUBTITLE = "How many bicycles will be needed tomorrow? Each helper only corrects what the ones before got wrong."
ABOUT = """
In a forest, all trees work at the same time and vote. In boosting they stand in a line. The first one guesses, the next one looks only at the mistakes that are left, and so on.

Each helper is tiny: one question, two numbers. Hundreds of them together make one of the strongest models for tables that exist. In competitions with tables, boosting has won more often than anything else.
"""
WORDS = [("residual", "what is still wrong: the truth minus the answer so far"), ("weak learner", "a very small model that is only a little better than guessing"), ("stump", "a tree with one single question"), ("learning rate", "which part of each correction is really used"), ("early stopping", "no more helpers once new examples get worse")]
CODE = ["best_stump", "Boosting"]
CASES = [("Time to learn, h helpers, n rows, k columns", "O(h · k · n) with sorted columns", "O(h · k · n log n)", "O(h · k · n log n), and one after another"), ("Time for one answer", "O(h)", "O(h)", "O(h)"), ("Space", "O(h)", "O(h)", "O(n + h)"), ("Quality", "good settings: hard to beat", "very good", "thousands of helpers on 40 days: they learn accidents")]
NOTE = "For plain amounts, \"what is still wrong\" is exactly the slope of the loss, turned round. So each helper is one step downhill, and that is where the word gradient comes from."
MISTAKES = [("As many helpers as possible", "Watch new examples, and stop when they get worse"), ("A learning rate of 1", "Smaller steps with more helpers are usually safer"), ("Growing the helpers at the same time", "Each one needs the mistakes of the one before. Only the work inside one helper can be split up.")]
USE = ["Tables, when the last bit of quality counts"]
AVOID = ["When there is no time to try settings: a forest is more forgiving", "Pictures, sound and texts"]
EXERCISES = [("The average is 63. The first helper says +25 for a warm day. The rate is 0.1. What is the answer now?", "63 + 2.5 = 65.5, so about 66."), ("Why can a team of stumps not learn that rain matters only when it is warm?", "Each stump looks at one column, and the results are only added. Trees with two or more questions can do it."), ("What is different from a forest?", "A forest works side by side and votes. Here each one works on the mistakes of the ones before, and all are added up.")]
SOURCES = ["Friedman, *Greedy Function Approximation: A Gradient Boosting Machine*, 2001.", "The bicycles are made up."]
HERO = 3
DAY = [(0, 63), (1, 66), (2, 68), (10, 80), (50, 107), (300, 133)]


def steps():
    return [
        step("Bicycles on a day", "How many bicycles tomorrow?",
             """A shop rents out bicycles. Every evening, the owner wonders how many she will need tomorrow. On a mild weekend with some rain, it was eighty-two. On a cold and wet weekday, it was none at all. She knows the temperature, the rain, and whether it is the weekend. Now she could ask a crowd of experts and take the average. That would be a forest. But she has another idea. She hires a team of very modest helpers, who work one after another. And each one only has to repair what the others have left
             wrong.""", dict(type="grid", rows=[["17.9", "4.0", "yes", "82"], ["33.3", "1.7", "yes", "94"], ["5.0", "3.7", "no", "0"]], col_labels=["degrees", "rain", "weekend", "bicycles"], cell_w=92, marks={f"{i},3": "hi" for i in range(3)}), "three of four hundred days"),
        step("The beginning: the average", "Begin with the simplest answer",
             """The beginning is easy. For every day, we say the average: sixty-three bicycles. That is wrong by thirty-nine on a normal day, which is terrible. But now we have something to work with. For each day, we write down what is still wrong. On the mild weekend, nineteen bicycles are missing. On the cold day, there are sixty-three too many. This list of mistakes is what the next helper gets. She does not care about bicycles at all. Her only task is: guess the
             mistakes.""", bars([("mild weekend", 19, "ok", "19 missing"), ("hot weekend", 31, "ok", "31 missing"), ("cold weekday", -63, "bad", "63 too many")], w=280, title="what is still wrong after saying 63"), "the mistakes are the new task"),
        step("The helpers", "A helper with one question",
             """How clever is a helper? Not at all. She may ask one single question, and give one number for each side. The first one says: is it colder than about eleven degrees? Then take away fifty-one. Otherwise add twenty-five. That is the smallest tree there is. It is a very rough correction, but it goes in the right direction. Then we work out the mistakes again, and give them to the next helper. She sees something a bit different, because a part of the mistake has already been
             repaired.""", dict(type="tree", nodes=[("q", "up to 10.7 degrees?", "hi"), ("a", "51 fewer", "bad"), ("b", "25 more", "ok")], edges=[("q", "a", "yes"), ("q", "b", "no")]), "one question, and two numbers"),
        step("One day, step by step", "Do not believe her completely",
             """There is one more rule, and it is important. We do not believe any helper completely. We take only a tenth of what she says. Why? If we believed the first one, her rough guess would go fully into the answer. With small steps, many others can have their say. Let us follow one day: a dry weekend with twenty-four degrees. We begin with sixty-three bicycles. After one helper, it is sixty-six. After ten, it is eighty. After fifty, one hundred and seven. And after three hundred, one hundred and thirty-three. Step by step, the answer comes closer
             to the truth.""", bars([("the average", 63, None), ("1 helper", 66, None), ("10 helpers", 80, "hi"), ("50 helpers", 107, "hi"), ("300 helpers", 133, "ok")], w=310, title="a dry weekend with 24 degrees"), "many small steps"),
        step("A team of small helpers", "Weak alone, strong together",
             """How good is the team on new days? One helper alone is wrong by thirty-six bicycles, hardly better than the average. Ten helpers are wrong by twenty-four, fifty by fourteen, and three hundred by eleven. Better than about eight is not possible, because pure chance plays a part. So three hundred helpers, who can do almost nothing alone, have together understood the weather, the weekend, and even that people do not like to ride in great
             heat.""", bars([("the average", 39, "bad"), ("1 helper", 36.2, "bad"), ("10 helpers", 24.3, "hi"), ("50 helpers", 14.3, None), ("300 helpers", 10.7, "ok")], w=310, title="wrong by how many bicycles"), "on new days"),
        step("Too many helpers on few days", "Too many helpers",
             """Can you have too many helpers? In a forest, more trees never do harm. Here they do! Suppose that we know only forty days. After a hundred helpers, the team is wrong by twelve bicycles on new days. We hire more and more, up to three thousand. On the known days, almost no mistake is left. But on new days it gets worse again, fourteen. What do helpers do when everything sensible has been repaired? They begin to repair accidents. So watch the new days, and send the team home when they stop getting
             better.""", dict(type="chart", x=(0, 4), y=(0, 24), xticks=[(.5, "5"), (1.3, "20"), (2.2, "100"), (3.6, "3,000")], xlabel="helpers", ylabel="wrong by, in bicycles", lines=[([(.5, 18.8), (1.3, 8.9), (2.2, 4.8), (3.6, .7)], "cold", "known days"), ([(.5, 22.1), (1.3, 14.2), (2.2, 12.3), (3.6, 14.2)], "bad", "new days")]), "known days get better for ever, new days do not"),
        step("One day, step by step", "What to remember",
             """To sum up. Begin with the average. Then let one small helper after another guess what is still wrong, and add a small part of each guess. Alone, a helper can do almost nothing, but hundreds of them make a very strong team. A forest works side by side and votes. Boosting works in a line, and each one learns from the mistakes of the others. That is why too many helpers can do harm. For tables with numbers, this simple idea is still among the best that
             there is.""", flow(("the average", "cold"), ("what is still wrong?", "hi"), ("a small correction", "ok"), back="again and again", box_w=180), "each one repairs what is left"),
    ]
