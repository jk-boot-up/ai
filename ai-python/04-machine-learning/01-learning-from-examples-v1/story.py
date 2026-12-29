"""The story of two pupils, two hundred apples and an honest exam."""

from course import bars, flow, step

TITLE = "Learning from Examples"
SUBTITLE = "Two pupils learn which apples taste good. One learns by heart, one looks for a rule. An exam shows who understood it."
ABOUT = """
Machine learning means: do not write the rule, but show examples, and let the computer find the rule. The great danger is that it learns the examples by heart and understands nothing.

That is why every project in this field keeps some examples back. A model is judged only by questions that it has never seen. This is the most important habit of all, and it is easy to break by accident.
"""
WORDS = [("training data", "the examples to learn from"), ("validation data", "the examples to choose with: which model, which settings"), ("test data", "the exam: used once, at the very end"), ("features", "what is known about each example, such as red and soft"),
         ("label", "the right answer"), ("generalise", "to do well on examples that were never seen"), ("data leak", "the exam questions were known before the exam")]
CODE = ["split", "Memory", "Rule", "mark"]
CASES = [("Time to learn, n examples", "O(n) by heart", "O(c · n) for c candidate rules", "O(c · n)"), ("Time for one answer", "O(1)", "O(1)", "O(1)"), ("Space", "a rule: one number", "O(1)", "by heart: O(n)"), ("Mark on new examples", "a good rule: as good as the data allow", "a little below the mark on known ones", "by heart: hardly better than guessing")]
NOTE = "One apple in ten is a surprise, so no pupil can reach more than about 90% in the long run. The 98% of the exam was partly luck, because it had only 40 apples."
MISTAKES = [("Judging a model by the examples it has learned from", "Keep examples back, always"), ("Trying ten models on the exam and taking the best", "Then the exam has become practice. Choose with the middle pile."), ("Splitting without shuffling", "If the list is sorted, the exam contains only bad apples"), ("The same apple twice, once in each pile", "Remove doubles before you split")]
USE = ["Every single project in machine learning"]
AVOID = ["Data that follow each other in time: there, learn from the past and test on the future, without shuffling"]
EXERCISES = [("Why does Memo get 65%, and not 50%?", "He says what is most common for every new apple, and more than half of the apples are bad."), ("Could any pupil reach 100% on fresh apples?", "No. One in ten is a surprise that nothing in the numbers explains."), ("A teacher uses last year's exam as this year's. Which of the pupils profits?", "Memo, if he has seen it. That is a data leak.")]
SOURCES = ["The apples are made up."]
HERO = 4


def steps():
    return [
        step("Two hundred apples", "Which apples taste good?",
             """You stand at the market in front of a mountain of apples, and you want the good ones. How do you know which ones they are? Nobody gives you a rule. But you have tasted two hundred apples in your life, and for each one you remember how red it was, how soft it was, and whether it was good. From that, you want to learn something for the next apple. This is machine learning in one sentence: we do not write down the rule, we show
             examples, and the computer has to find the rule itself.""", dict(type="grid", rows=[["2.4", "5.4", "bad"], ["6.0", "6.3", "good"], ["0.1", "8.4", "bad"], ["2.3", "10.0", "bad"]], col_labels=["red", "soft", "taste"], cell_w=90, marks={"0,2": "bad", "1,2": "ok", "2,2": "bad", "3,2": "bad"}), "four of the two hundred apples"),
        step("Two pupils learn", "Two pupils learn",
             """Two pupils get the same apples to learn from. The first one is Memo. He learns all of them by heart: the one with this red and that soft was bad, the next one was good, and so on. One hundred and twenty apples, without a single mistake. The other one is Ruth. She is too lazy for that. She looks for a rule, and finds one: an apple is good if its red is more than its soft, plus one. That is all she remembers, one short sentence. Which of the two would you ask at the market?""",
             flow(("120 apples", None), ("Memo: all by heart", "bad"), ("Ruth: one rule", "ok"), box_w=190), "the same apples, two ways to learn"),
        step("Asked about the apples they have learned from", "The wrong question",
             """First, we ask about the same apples again, the ones that they have learned from. Memo gets one hundred percent! Ruth gets only eighty-six, because some apples do not follow her rule. So Memo is better? A bad teacher would say so, and give him the prize. But think for a moment. What have we really found out? Only that Memo has a good memory. We already know how these apples taste. What we want to know is how the next apple tastes.""",
             bars([("Memo", 100, "hi", "100%"), ("Ruth", 86, None, "86%")], w=330, title="asked about known apples"), "Memo seems to be better"),
        step("Asked about new apples", "The right question",
             """Now we ask about forty new apples, which neither of them has ever seen. Memo looks into his memory, finds nothing, and just says what is most common. He gets sixty-five percent. Ruth uses her rule, and gets ninety. Everything has turned round! Memo has learned, but he has understood nothing. When a model shines on what it knows and fails on what is new, people call it overfitted. It is the most common illness in machine learning, and the only way to discover it is to ask about
             something new.""", bars([("Memo", 65, "bad", "65%"), ("Ruth", 90, "ok", "90%")], w=330, top=100, title="asked about new apples"), "now Ruth is better"),
        step("Three piles", "Three piles",
             """So before anybody learns, we shuffle the apples, and deal three piles. The large one, with one hundred and twenty apples, is for learning. The next one, with forty, is for choosing: shall we take Memo or Ruth? The last one, also with forty, is the exam. Why do we need an extra pile for the exam? Because we have chosen with the middle one, and so it is a little used up. Perhaps Ruth was only lucky there. The exam is used once, at the very end, and never before. Keep it in a drawer, and do not
             peep.""", bars([("learning", 120, "cold"), ("choosing", 40, "hi"), ("the exam", 40, "ok")], w=330), "120 apples, 40 apples, 40 apples"),
        step("When the exam questions leak out", "When the exam leaks out",
             """What if Memo has seen the exam questions before, by accident? Then he gets one hundred percent, and everybody is impressed. But on a thousand fresh apples, he gets fifty-nine. This happens in real projects all the time. The same photo is in both piles. Or a column gives the answer away, like the date of the refund when you ask who will complain. So here is a rule for life: if a result is too good to be true, do not celebrate. Look for the leak.""",
             bars([("the exam he has seen", 100, "bad", "100%"), ("fresh apples", 59, None, "59%")], w=310), "too good to be true"),
        step("How many examples are enough", "How many examples are enough?",
             """One last question. How many apples must Ruth taste? With only five, she finds a bad rule, and gets about seventy percent. With twenty, it is eighty-four. With a hundred, it is eighty-nine, and with five hundred it is ninety. More than that is not possible, because one apple in ten is simply a surprise. So the first examples help a lot, and later ones help less and less. If you are stuck, do not always ask for more examples. Perhaps you need to look at something else: not only at red and soft, but also at the
             smell.""", dict(type="chart", x=(0, 520), y=(60, 100), xlabel="apples to learn from", ylabel="right answers in percent", lines=[([(5, 71), (20, 84), (100, 89), (500, 90)], "ok", "Ruth"), ([(0, 90), (520, 90)], "muted")], points=[(5, 71, "ok"), (20, 84, "ok"), (100, 89, "ok"), (500, 90, "ok")]), "it grows quickly, and then hardly at all"),
        step("Asked about new apples", "What to remember",
             """To sum up. In machine learning, you show examples, and the computer finds the rule. Learning by heart is not understanding. So always ask about something new. Make three piles before you begin: one for learning, one for choosing, and one for the exam. The exam stays in the drawer until the end. If a result is too good to be true, look for a leak. And if somebody tells you proudly how good a model is, you now know what to ask: on which examples?""",
             flow(("learning", "cold"), ("choosing", "hi"), ("the exam", "ok")), "on which examples was it tested?"),
    ]
