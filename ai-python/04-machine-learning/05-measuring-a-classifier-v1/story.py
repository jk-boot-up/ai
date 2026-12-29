"""The story of a smoke alarm that never rings, and is right in 98 of 100 nights."""

from course import bars, step

TITLE = "Measuring a Classifier"
SUBTITLE = "A smoke alarm that never rings is right in 98 of 100 nights. So being right is not enough."
ABOUT = """
"Our model is 98% accurate" can be worth nothing. If something is rare, like a fire, an illness or a fraud, a program that never says yes is nearly always right, and completely useless.

There are two better questions. Of all alarms, how many were real? And of all fires, how many were found? You cannot have both at their best, so somebody has to decide which mistake is worse.
"""
WORDS = [("accuracy", "the share of right answers"), ("precision", "of all alarms, how many were real?"), ("recall", "of all fires, how many were found?"), ("confusion matrix", "the four counts: found, missed, false alarm, calm"), ("F1", "one number for precision and recall, only high if both are high"), ("ROC curve", "fires found against false alarms, for every possible limit"), ("AUC", "the area under it: 0.5 is guessing, 1 is perfect")]
CODE = ["Counts", "count", "roc", "area", "cheapest"]
CASES = [("Time to count, n nights", "O(n)", "O(n)", "O(n)"), ("Time for all limits at once", "O(n log n)", "O(n log n)", "O(n log n)"), ("Space", "O(1)", "O(n)", "O(n)")]
MISTAKES = [("Reporting only the accuracy", "Always say how rare the thing is, and give precision and recall"), ("Choosing the limit on the nights of the exam", "Choose it on other nights, or you fool yourself"), ("Maximising F1 without thinking", "It treats both mistakes as equally bad. For a smoke alarm they are not."), ("Comparing the precision of two towns", "Where fires are rarer, precision falls, even with the same alarm")]
USE = ["Every question with yes or no, above all when yes is rare"]
AVOID = ["Amounts such as prices: measure how far off they are"]
EXERCISES = [("An alarm rings every night. What are its precision and recall?", "Recall 100%, precision about 2%, the share of nights with a fire."), ("Spam filter: which mistake is worse?", "A good mail in the spam folder. So you want high precision, and accept some spam."), ("With limit 5, how many false alarms come for each real one?", "240 for 109, so a little more than two.")]
SOURCES = ["Fawcett, *An Introduction to ROC Analysis*, 2006.", "The nights are made up."]
HERO = 2


def four(c, title=None):
    return dict(type="grid", rows=[[f"found {c[0]}", f"missed {c[2]}"], [f"false alarm {c[1]}", f"calm {c[3]}"]], row_labels=["fire", "no fire"], col_labels=["alarm rings", "it is silent"], cell_w=170, cell_h=54, marks={"0,0": "ok", "0,1": "bad", "1,0": "hi"}, title=title)


def steps():
    return [
        step("The laziest alarm in the world", "The laziest alarm in the world",
             """An inventor shows you his new smoke alarm. It is right in ninety-eight of a hundred nights, he says proudly. You look inside, and the box is empty. It never rings. How can it be right so often? Because fires are rare. In five thousand nights, there were one hundred and thirteen fires. In all other nights, silence was the right answer. So this empty box is almost always right, and people would die. Whenever somebody tells you how often a program is right, ask first: how rare is the thing it is
             looking for?""", four([0, 0, 113, 4887]), "right in 98 percent of all nights, and useless"),
        step("Two better questions", "Four boxes",
             """Let us count more carefully. Every night belongs into one of four boxes. There was a fire, and the alarm rang: found. There was a fire, and it was silent: missed. There was no fire, and it rang anyway, because of burnt toast: a false alarm. And there was no fire and no ringing: a calm night. We set our alarm to a middle value. It finds one hundred and nine fires, and misses four. But it also rings two hundred and forty times for nothing. From these four numbers, everything else
             follows.""", four([109, 240, 4, 4538]), "every night is in one of four boxes"),
        step("Two better questions", "Two better questions",
             """There are two questions that really matter. The first: when it rings, is there really a fire? It rang three hundred and forty-nine times, and one hundred and nine were real. That is thirty-one percent, and it is called precision. The other question: when there is a fire, does it ring? One hundred and nine of one hundred and thirteen were found. That is ninety-six percent, and it is called recall. Do not learn the words by heart, keep the questions. Can I believe the alarm? And can I
             sleep in peace?""", bars([("can I believe it?", 31, "hi", "31%"), ("can I sleep in peace?", 96, "ok", "96%")], w=300, top=100), "precision, and recall"),
        step("More sensitive, or less", "You cannot have both",
             """The alarm has a small screw, which sets from how much smoke on it rings. Turn it down, and it becomes very sensitive. It finds every single fire, but it rings almost two thousand times for nothing. After a week, you will take the battery out. Turn it up, and nearly every alarm is real, but about half of the fires are missed. So the more you win on one side, the more you lose on the other. The screw does not make the alarm better or worse. It only decides which kind of
             mistake you will make.""", dict(type="chart", x=(3, 7), y=(0, 100), xlabel="the limit for the smoke", ylabel="percent", xticks=[3, 4, 5, 6, 7], lines=[([(3, 100), (4, 98), (5, 96), (6, 81), (7, 57)], "ok", "fires found"), ([(3, 6), (4, 12), (5, 31), (6, 64), (7, 88)], "hi", "real alarms")]), "one goes up, the other goes down"),
        step("What does a mistake cost", "Which mistake is worse?",
             """So where do you set the screw? That is not a question for a computer. Ask what each mistake costs. If a missed fire is as bad as twenty false alarms, the middle position is best. If a missed fire is as bad as a thousand false alarms, you turn it far down, and you live with the ringing. For a smoke alarm in a hospital, that is right. For a spam filter it is the other way round. A bit of spam does no harm, but a lost letter does. So always think about the people who pay for
             the mistake.""", bars([("a missed fire counts 20", 240, "hi", "4 missed, 240 false alarms"), ("it counts 1,000", 1750, "ok", "none missed, 1,750 false alarms")], w=200), "the price decides where the limit is"),
        step("One number for all limits", "Which alarm is the better one?",
             """And how do you compare two alarms, if each of them has such a screw? Here is a nice way. Take one night with a fire and one without, both by chance. How often does the alarm measure more smoke in the night with the fire? An alarm that only guesses gets it right in half of the cases. A perfect one always does. Ours is right in ninety-nine of a hundred pairs. This number does not depend on the screw. It says how well the alarm can tell the two apart, and that is the quality of the
             invention.""", bars([("guessing", 50, None, "0.50"), ("our alarm", 99, "ok", "0.99"), ("perfect", 100, "cold", "1.00")], w=330, top=100), "how often is the order right?"),
        step("Two better questions", "What to remember",
             """To sum up. Being right most of the time can be worth nothing, if the thing you look for is rare. Count four boxes: found, missed, false alarm, and calm. Then ask two questions. When it rings, is it real? And when it is real, does it ring? A more sensitive alarm wins on one side and loses on the other. Which mistake is worse is a question for people, not for the program. The next time somebody shows you an accuracy, you will look inside the box.""",
             four([109, 240, 4, 4538]), "look inside the box"),
    ]
