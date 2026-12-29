"""The story of the apples, told with the library that most people use."""

from course import bars, flow, step

TITLE = "Learning from Examples with scikit-learn"
SUBTITLE = "Fit, predict, score: three words that work for every model. And five exams are fairer than one."
ABOUT = """
scikit-learn is the toolbox of classic machine learning. Its great idea is that all models look the same from outside: `fit` learns from examples, `predict` answers questions, and `score` gives a mark. Whoever knows one of them knows them all.

This project uses it for the apples of the hand-written form, and adds something new. One exam can be lucky, so we hold five.
"""
WORDS = [("X and y", "the table with what is known, and the column with the right answers"), ("fit", "learn from examples"), ("predict", "answer for new examples"), ("baseline", "a very simple answer that every real model has to beat"), ("cross-validation", "every pile is the exam once, and the marks are averaged"), ("stratify", "keep the share of good and bad the same in every pile")]
CODE = ["learners", "marks", "five_exams"]
CASES = [("Time for one exam", "one time fit", "one time fit", "one time fit"), ("Time for five exams", "five times fit", "five times fit", "five times fit: too much for very large models"), ("Space", "O(n)", "O(n)", "O(n)"), ("How far one exam can be off", "many examples: hardly", "here: from 78% to 92%", "a handful of examples: anything is possible")]
MISTAKES = [("No baseline", "90% sounds good. If 90% of all apples are good, it is worth nothing."), ("Looking for the best seed", "Trying splits until the mark looks nice is cheating yourself"), ("Preparing the data before the split", "If the average of all rows is used, the exam has leaked. A later project shows how to do it right.")]
USE = ["Small and medium tables", "Comparing several models quickly and fairly"]
AVOID = ["Pictures and texts in large numbers: neural networks are better there"]
EXERCISES = [("Add a decision tree to the learners. What do you have to change elsewhere?", "Nothing. It has fit and predict as well."), ("Why does \"always the same\" get exactly 60%?", "60% of these apples are of one kind, and that is all it ever says."), ("When would you use ten exams in place of five?", "With few examples: each time, more of them are left for learning. It takes twice as long.")]
SOURCES = ["Pedregosa and others, *Scikit-learn: Machine Learning in Python*, 2011."]
HERO = 4


def steps():
    return [
        step("A table and a column of answers", "The same apples, a ready-made toolbox",
             """The apples are back. This time we do not write the learner ourselves. We use a toolbox that almost everybody uses for this. It wants the examples in a certain form. There is a table, with one row for each apple, and one column for each thing we know: how red, and how soft. By habit, this table is called big X. And there is a list with the right answers, good or bad, called small y. If you can bring your problem into this form, a table and a list of answers, then the whole toolbox is open to
             you.""", dict(type="grid", rows=[["0.9", "2.4", "bad"], ["8.0", "5.8", "good"], ["0.9", "4.3", "bad"]], col_labels=["red", "soft", "answer"], cell_w=100, marks={"0,2": "hi", "1,2": "hi", "2,2": "hi"}), "X is the table, y is the last column"),
        step("Fit and predict", "Fit and predict",
             """Every model in this toolbox has the same two commands. The first is fit. It means: here are examples with answers, learn from them. The other one is predict. It means: here is something new, what do you think? We fit a model with one hundred and fifty apples. Then we ask about a very red and firm one. The answer is: good. And we can ask how sure it is: ninety percent. That is wise, because one apple in ten is a surprise. The great thing is that these two commands stay the same,
             whichever model you take.""", flow(("examples with answers", "cold", "fit"), ("model", "hi"), ("answer for a new one", "ok", "predict"), box_w=200), "fit, then predict"),
        step("Three models, one exam", "Three models, one exam",
             """Because all models look the same from outside, comparing them is easy. We take three. One learns by heart, one draws a straight line between good and bad. And one is as stupid as possible: it always gives the most common answer. Why that one? Because it tells us what any fool can reach. Here it is sixty percent. The one that learns by heart gets one hundred percent on known apples, but eighty-two on new ones. The straight line gets eighty-five and ninety. So the line wins, and it is much better
             than the fool.""", bars([("always the same", 60, None, "60%"), ("by heart", 82, "hi", "82%"), ("a straight line", 90, "ok", "90%")], w=320, top=100, title="on new apples"), "the simplest answer is the yardstick"),
        step("One exam can be lucky", "One exam can be lucky",
             """But can we trust a single exam? Let us try something. We take the same apples and the same model, but we shuffle them differently twenty times. So each time, other apples are in the exam. The marks run from seventy-eight to ninety-two percent! Nothing about the model has changed. Only the luck of the draw was different. So if you tell your boss that your model has ninety percent, and a colleague has eighty-eight, that may mean nothing at all.""",
             dict(type="chart", x=(70, 100), y=(0, 2), h=130, yticks=[], xlabel="mark in percent", segments=[(78, 1, 92, 1, "hi")], points=[(78, 1, "bad", "unlucky"), (92, 1, "ok", "lucky")]), "the same model, twenty different exams"),
        step("Five exams", "Five exams are fairer than one",
             """The cure is simple. Cut the apples into five piles. In the first round, pile one is the exam, and the model learns from the other four. In the next round, pile two is the exam, and so on. After five rounds, each apple has been in an exam exactly once. Then take the average. This is called cross-validation. The straight line gets eighty-six percent on average, and learning by heart gets seventy-eight. Look at the single marks as well: if they differ a lot, you know how unsure the average is.""",
             dict(type="grid", rows=[["exam" if r == c else "learn" for c in range(5)] for r in range(5)], row_labels=["90%", "82%", "88%", "80%", "90%"], cell_w=84, cell_h=40, marks={f"{i},{i}": "ok" for i in range(5)}), "each pile is the exam once"),
        step("Fit and predict", "What to remember",
             """To sum up. Bring your problem into a table and a list of answers. Every model learns with fit, and answers with predict. Always compare with the simplest answer that you can think of, because that shows what a mark is worth. One exam can be lucky, so hold five, and take the average. The toolbox does the calculating, and it is very good at that. But asking the right question, about new examples and a fair exam, is still your job.""",
             flow(("fit", "cold"), ("predict", "hi"), ("five exams", "ok")), "three words that work for every model"),
    ]
