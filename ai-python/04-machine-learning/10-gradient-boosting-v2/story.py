"""The story of a bicycle rental with a broken rain gauge."""

from course import bars, flow, step

TITLE = "Gradient Boosting with scikit-learn"
SUBTITLE = "A broken rain gauge, a team that goes home by itself, and an answer that says between 110 and 189 bicycles."
ABOUT = """
The library's helpers are trees with several questions, and they are quick: they sort all values into a few hundred boxes first. They stop by themselves when nothing gets better, and they do not mind if a value is missing.

And they can answer the question that a boss really asks. Not "how many bicycles?", but "how many must I have ready to be on the safe side?"
"""
WORDS = [("histogram trees", "all values are first sorted into at most 255 boxes, so that far fewer borders must be tried"), ("early stopping", "no more trees once a part that was kept aside stops getting better"), ("missing value", "a hole in the table, written as NaN"), ("quantile", "the 0.9 quantile is the number that is not exceeded on 90% of the days")]
CODE = ["boosting", "rivals", "between", "filled"]
CASES = [("Time to learn, h trees, n rows, k columns", "O(k · n) and an early stop", "O(h · k · n)", "O(h · k · n)"), ("Time for one answer", "O(h)", "O(h · depth)", "O(h · leaves)"), ("Space", "O(k · n) small boxes", "the same", "the same, plus the trees")]
MISTAKES = [("Filling holes with zero", "Zero rain is something different from unknown rain. Leave the hole in."), ("Believing in \"80% in between\"", "Count it on new days. With large trees it was only 70% here, with small ones 78%."), ("Guessing the number of trees", "Allow many, and let it stop by itself")]
USE = ["Large tables with holes, where quality counts", "When you need a range and not only one number"]
AVOID = ["Values far outside of what was seen, such as a day with 45 degrees"]
EXERCISES = [("The boss hates it when there are too few bicycles. Which number should she use?", "The high one: on about nine of ten days it is enough."), ("Why is the answer for unknown rain, 149, closer to the dry one, 178?", "On most days there is little rain. Unknown is a mixture of all days."), ("The low number for a cold day is -1. What would you do?", "Cut it off at zero. A tree does not know that fewer than none is impossible.")]
SOURCES = ["Ke and others, *LightGBM*, 2017, is the model for the library's quick trees.", "The bicycles are made up."]
HERO = 4


def steps():
    return [
        step("Days with holes", "The rain gauge is broken",
             """The bicycle rental has grown. There are now two thousand days in its list, and the month is written down as well. But the rain gauge is a cheap one. On one day in ten it did not work, and then there is a hole in the table. What do we do with the holes? We could throw these days away, and lose two hundred. We could write a zero, but that would be a lie: it would mean that it was dry. Most models refuse to work with holes. This one does
             not.""", dict(type="grid", rows=[["2.5", "1.4", "yes", "1"], ["20.8", "0.7", "no", "110"], ["10.3", "1.7", "no", "23"], ["18.0", "", "no", "61"]], col_labels=["degrees", "rain", "weekend", "bicycles"], cell_w=92, marks={"0,3": "hi", "1,3": "hi", "2,3": "hi", "3,1": "bad", "3,3": "hi"}), "a hole is not a zero"),
        step("Three models", "Three models compete",
             """We let three models compete. A straight line is wrong by seventeen bicycles. It cannot understand that people like warm days, but not very hot ones. A forest with a hundred trees is wrong by seven point four. And boosting, by seven point three. So the two are practically equal! That happens often. Boosting tends to win by a hair if you take care of the settings. The forest is content without any care. If somebody tells you that one of them is always better, ask on which
             table.""", bars([("a straight line", 17.1, "bad", "17.1"), ("a forest", 7.4, "ok", "7.4"), ("boosting", 7.3, "ok", "7.3")], w=320, title="wrong by how many bicycles"), "the forest and boosting are almost equal"),
        step("It stops by itself", "The team goes home by itself",
             """Do you remember that too many helpers do harm? The library takes care of that. We allow a thousand trees. It keeps a tenth of the days aside, without being asked, and looks at them after each new tree. When nothing has improved there for a while, it stops. Here that happened after one hundred and thirty-six trees. You do not have to guess the number any more. You only say how many are allowed at most, and how small the steps should
             be.""", bars([("allowed", 1000, None, "1,000"), ("really used", 136, "ok", "136")], w=330), "no more improvement, so it stops"),
        step("A hole is a value too", "A hole is a value too",
             """How does it deal with the holes? When a tree asks about the rain, the days without a value must go somewhere, left or right. The tree simply tries out both, and keeps what works better. So unknown becomes a value of its own. Take a warm weekend in June. Without rain, it expects one hundred and seventy-eight bicycles. With heavy rain, only thirty-eight. And if the rain is unknown, one hundred and forty-nine. That is sensible. Most days are rather dry, but you never
             know.""", bars([("no rain", 178, "ok", "178"), ("unknown", 149, "hi", "149"), ("heavy rain", 38, "bad", "38")], w=320, title="a warm weekend in June"), "unknown lies in between"),
        step("How many to have ready", "How many must be ready?",
             """Now the boss comes in. She does not want to know how many bicycles are needed on average. She asks: how many must I have ready, so that it is almost always enough? For that, we train two models. One gives a low number, and only one day in ten falls below it.
             The other gives a number that is passed only one time in ten. For the warm weekend, that is between one hundred and ten and one hundred and eighty-nine. On a cold and rainy day, at most
             eighteen.""", dict(type="chart", x=(0, 200), y=(0, 3), xlabel="bicycles", segments=[(110, 2, 189, 2, "ok"), (0, 1, 18, 1, "cold")], points=[(110, 2, "ok"), (189, 2, "ok"), (0, 1, "cold"), (18, 1, "cold")], labels=[(150, 2.35, "a warm weekend", "ok"), (42, 1.35, "a cold, wet day", "cold")]), "not one number, but a range"),
        step("How many to have ready", "Check the promise",
             """The promise was that eight of ten days lie in between. Is that true? We count it on a thousand new days: seventy-eight percent. That is nearly right. But it was not so at first. With larger trees, only seventy percent of the days were in between, because the models were too sure of themselves. If somebody promises you a range, always count afterwards how often the truth was really inside. A forecast that is too sure of itself is more dangerous than one that is
             wrong.""", bars([("the plan", 80, None, "80%"), ("small trees", 78, "ok", "78%"), ("larger trees", 70, "bad", "70%")], w=320, top=100, title="new days that lie in between"), "count how often the truth was inside"),
        step("Three models", "What to remember",
             """To sum up. Boosting from the library is quick, and very good with tables. It stops by itself when nothing gets better, so allow many trees. Do not fill holes with zeros, for it can work with unknown values. A forest is often just as good, with less care. And if somebody has to plan with your answer, do not give one number only. Give a range, and check on new days whether it keeps its promise.""",
             flow(("a table with holes", "cold"), ("boosting", "hi"), ("a range to plan with", "ok"), box_w=180), "quick, robust, and honest about its doubts"),
    ]
