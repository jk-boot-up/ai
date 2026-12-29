"""The story of an alarm that knows burnt toast from a fire."""

from course import bars, flow, step

TITLE = "Measuring a Classifier with scikit-learn"
SUBTITLE = "Quiet, toast or fire: one table shows who is mistaken for whom, and rare fires need the right measure."
ABOUT = """
With three kinds of nights there are nine boxes to count, not four. The library counts them, and a single table shows which kinds are mistaken for each other.

The project then does what is often done wrong: it chooses the limit on separate nights, and it shows why one popular measure looks wonderful even when fires are extremely rare.
"""
WORDS = [("confusion matrix", "rows say what it was, columns say what the model said"), ("macro average", "every kind counts the same, no matter how rare it is"), ("average precision", "the area under precision and recall; it shows honestly how hard rare things are"), ("class weight", "how much one example counts while learning")]
CODE = ["table", "limit_for", "summary", "model"]
CASES = [("Time to measure, n nights", "O(n)", "O(n log n) for the curves", "O(n log n)"), ("Space", "O(kinds²)", "O(n)", "O(n)"), ("The ROC area for very rare things", "both curves are high", "the ROC area looks better than life", "0.999 with a thousand false alarms for each fire")]
MISTAKES = [("Reading the table the wrong way round", "In scikit-learn, rows are the truth, and columns are the answers"), ("Choosing the limit on the exam", "Use a pile of its own for that"), ("Only the ROC area for rare things", "Look at precision and recall as well"), ("Balanced weights, and then trusting the chances", "They make fires look more common than they are. The chances are no longer honest.")]
USE = ["Several kinds, rare kinds, and any model before it goes into real use"]
AVOID = ["One single number for everything: always look at the table once"]
EXERCISES = [("How many fires were taken for toast?", "54. These are the most dangerous mistakes in the table."), ("Why is the limit only 3%?", "Because fires are rare, a chance of 3% is already far more than usual."), ("Fires become ten times rarer. What happens to the ROC area and to the precision?", "The area stays the same, and the precision falls a lot: the same false alarms, but fewer real ones.")]
SOURCES = ["Saito and Rehmsmeier, *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*, 2015."]
HERO = 0


def steps():
    return [
        step("Three answers in one table", "Quiet, toast or fire?",
             """The inventor has built a better alarm. It measures smoke and heat, and it gives one of three answers: a quiet night, burnt toast, or a fire. It is right in ninety-six of a hundred nights. We have learned not to be impressed by that. So we make a table. For each kind of night, we count what the alarm said. On nights with a fire, it said fire one hundred and forty-one times, toast fifty-four times, and quiet four times. So the total looked great, and yet more than a quarter of the fires were
             taken for something else.""", dict(type="grid", rows=[["8,711", "103", "1"], ["202", "763", "21"], ["4", "54", "141"]], row_labels=["quiet", "toast", "fire"], col_labels=["said quiet", "said toast", "said fire"], cell_w=108, cell_h=50, marks={"0,0": "ok", "1,1": "ok", "2,2": "ok", "2,1": "bad", "2,0": "bad"}), "each row is one kind of night"),
        step("One look at each row", "Ask for each kind",
             """We ask our two questions for each kind of night. Quiet nights: found ninety-nine percent. Of course, there are so many of them. Toast: seventy-seven percent. And fires: only seventy-one percent. The rarest kind is the most important one, and it is the worst. That is no accident. While learning, the model wants to be right as often as possible, and a few fires among ten thousand nights hardly count. So always look at the rare kinds one by one. An average hides them.""",
             bars([("quiet", 99, None, "99%"), ("toast", 77, "hi", "77%"), ("fire", 71, "bad", "71%")], w=330, top=100, title="how many of them were found"), "the rarest kind is the worst"),
        step("A limit that finds 95 of 100 fires", "Set the screw on other nights",
             """Seventy-one percent is not enough. We want to find ninety-five of a hundred fires. So we do not wait until fire is the likeliest answer. We ring much earlier. But from which chance on? We must not look that up in the exam nights, because then we would fool ourselves. So we take a separate pile of nights, and find the limit there. It is only three percent! Then comes the exam, on new nights: ninety-six percent of the fires are found. The price is about three hundred false alarms in ten thousand
             nights.""", flow(("nights to learn", "cold"), ("nights to set the limit", "hi"), ("nights for the exam", "ok"), box_w=200), "three piles, once more"),
        step("Rare things need the right curve", "A number that flatters",
             """There is a popular number that sums up an alarm: how often it puts a fire before a quiet night. Ours gets practically one point zero, which is perfect. Now we move to a town where fires are ten times rarer. The number stays the same, practically perfect. But life there is different. There are ten times fewer fires, and just as many burnt toasts. So most alarms are false. The other measure, which looks at precision, tells the truth: it falls from eighty-five to fifty-eight. For rare things, do not
             trust the number that always looks good.""", bars([("20 fires in 1,000 nights", .85, "ok", "0.85"), ("2 fires in 1,000 nights", .58, "bad", "0.58")], w=280, top=1, title="precision and recall in one number"), "the same alarm, in a town with fewer fires"),
        step("Make the rare ones count more", "Make the rare ones count more",
             """There is another way to help the fires. While learning, we let each fire count as much as many quiet nights together, so that all three kinds weigh the same. It is one word in the code. Now the alarm finds eighty-five percent of the fires, in place of seventy-one. But the false fire alarms go up from twenty-two to one hundred and eighteen. It is the same screw again, only in another place. Nothing is free. The model still knows just as much as before. It only decides
             more carefully.""", bars([("as it is", 71, None, "71%, with 22 false"), ("balanced", 85, "ok", "85%, with 118 false")], w=240, top=100, title="fires found"), "more fires found, more false alarms"),
        step("Three answers in one table", "What to remember",
             """To sum up. With several kinds of answers, make a table: one row for what it was, one column for what was said. Look at the rare kinds one by one, because the average hides them. Set the limit on nights that are not in the exam. For rare things, use a measure that asks how many alarms were real. You can let rare examples count more, and then you get more finds and more false alarms. No single number tells everything. So always look at the whole table once, before you let a
             program loose on people.""", dict(type="grid", rows=[["8,711", "103", "1"], ["202", "763", "21"], ["4", "54", "141"]], row_labels=["quiet", "toast", "fire"], col_labels=["said quiet", "said toast", "said fire"], cell_w=108, cell_h=50, marks={"0,0": "ok", "1,1": "ok", "2,2": "ok", "2,1": "bad", "2,0": "bad"}), "look at the whole table once"),
    ]
