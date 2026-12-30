"""The story of a bank that measures every group, and every combination of groups."""

from course import bars, flow, step

TITLE = "Is the Model Fair?"
SUBTITLE = "The valley is worse off, and so are the young. But how do those fare who are both? Almost nobody looks there."
ABOUT = """
We measured two groups by hand, and found that good payers in the valley got fewer loans. A finished library measures any number of groups, and all their combinations. There, something comes to light that neither of the two numbers had shown.

After that, you repair it, at three different places: with better answers to learn from, during the learning, and at the very end. Each of them has a price, and none of them takes the decision off your hands.
"""
WORDS = [("intersectional fairness", "looking at people who belong to several groups at once"), ("true positive rate", "how many of the good payers get a yes"), ("in-processing", "stepping in while the model is learning"), ("post-processing", "stepping in after the learning, with a limit for each group"), ("confidence", "how far a number can be trusted if only a few people stand behind it")]
CODE = ["measure", "gap", "plain", "while_learning", "afterwards", "people"]
CASES = [("Time to measure n people", "O(n)", "O(n)", "O(n)"), ("Number of groups with k properties of two kinds each", "O(k), one at a time", "O(2^k)", "O(2^k), and then most groups are tiny"), ("Time for learning with a condition", "a few normal trainings", "about twenty normal trainings", "it finds no solution")]
NOTE = "The people are invented, so that we know the truth: all four groups pay back equally often. In real life, you do not know that, and have to find it out first."
MISTAKES = [("Measuring each property only by itself", "The worst off are often those who belong to two groups at once"), ("Drawing conclusions from thirty people", "With small numbers, a gap of thirty percent can be pure chance"), ("Leaving the choice to the library", "It can fulfil a condition. Which one is right has to be decided by people, and often there is a law about it.")]
USE = ["Whenever a model decides about people: loans, jobs, flats, schools"]
AVOID = ["Limits for each group where the law forbids treating people differently because of their group. Ask somebody who knows."]
EXERCISES = [("The valley has 55 percent, and the young have 53. What do the young people in the valley have?", "Only 36 percent. You cannot work that out from the other two, but have to measure it."), ("What does it cost to press the gap down to 1 percent during the learning?", "About three percentage points of right decisions: 69.7 instead of 72.4."), ("With 100 people, the gap is anywhere between 0 and 33 percent. What does that mean?", "That with so few people you cannot say anything. Collect more before you judge.")]
SOURCES = ["Agarwal and others, *A Reductions Approach to Fair Classification*, 2018; Hardt, Price and Srebro, *Equality of Opportunity in Supervised Learning*, 2016; Buolamwini and Gebru, *Gender Shades*, 2018."]
HERO = 1


def steps():
    return [
        step("Each group by itself", "Each group by itself",
             """A bank asks a model who should get a loan. It has learned from the decisions of the past. We only look at people who would pay their loan back, so all of them deserve a yes. On the hill, seventy percent of them get one. In the valley, fifty-five. That is not good. Then we look at the age. Of the older ones, seventy percent get a loan, and of the young ones fifty-three. Not good, either. So there are two problems, each about fifteen percent in size. You could write that in a report, close the folder, and go home. But something is still hidden in
             there.""", bars([("hill", 70, "ok", "70%"), ("valley", 55, "bad", "55%"), ("older", 70, "ok", "70%"), ("young", 53, "bad", "53%")], w=250, top=100, title="good payers who get a loan"), "two problems, or is it more?"),
        step("Two things at once", "Two things at once",
             """What about people who are both, young and from the valley? With a library, that is a single line. Older people on the hill: seventy-three percent. Older ones in the valley: sixty-six. Young ones on the hill: sixty-five. So far, that is bearable. And young people in the valley? Thirty-six percent. Only about one in three gets the loan that they have earned. They were hidden in both averages, because the others pulled the numbers up. More than a thousand people, and nobody had noticed. The gap is not fifteen percent, but thirty-seven. So always look at the
             combinations.""", dict(type="grid", rows=[["73%", "65%"], ["66%", "36%"]], row_labels=["hill", "valley"], col_labels=["older", "young"], cell_w=110, marks={"0,0": "ok", "0,1": "hi", "1,0": "hi", "1,1": "bad"}), "hidden in both of the averages"),
        step("Three places to step in", "Three places to step in",
             """You can step in at three places. First, before the learning: we no longer show the model what the clerks decided, but who really paid back. The gap shrinks to seventeen percent, and it even gets better. Second, during the learning: we say, be as right as you can, but the groups may only differ by one percent. That works. It costs nearly three percentage points of right decisions. Third, at the end: each group gets a limit of its own. The gap is five percent, and nothing is lost. But for that, you have to ask everybody for their group, and in some countries, that is
             forbidden.""", bars([("nothing done", 37, "bad", "37%"), ("better answers", 17, "hi", "17%"), ("while learning", 1, "ok", "1%"), ("a limit for each group", 5, "ok", "5%")], w=230, title="gap between the groups"), "before, during, or after"),
        step("Small groups are uncertain", "Small groups are uncertain",
             """One word of warning. Suppose you have only a hundred people. We tried that twenty times, with different ones. Sometimes there was no gap at all between hill and valley, and sometimes it was thirty-three percent. With the same model! It was only chance. With a thousand people, it lies between one and ten percent, and with eight thousand, between two and eight. The more groups you combine, the fewer people are left in each of them. So write down next to every number how many people stand behind it. If you find a gap with thirty people, it is a reason to look, and not yet a
             proof.""", bars([("100 people", 33, "bad", "0 to 33%"), ("1,000 people", 10, "hi", "1 to 10%"), ("8,000 people", 8, "ok", "2 to 8%")], w=250, title="gap that is measured"), "a reason to look, and not yet a proof"),
        step("Two things at once", "What to remember",
             """To sum up. Measure each group, and then the combinations, because the worst off often belong to two groups at once. You can step in before the learning, during it, or afterwards. Better answers to learn from are the best start, because they cost nothing. Write down how many people stand behind each number. And remember that a library can fulfil a condition, but it cannot tell you which one is just. Now suppose that the bank is fair, and Ben is turned down all the same. He asks why. Can a library answer that, even with many
             columns?""", flow(("measure combinations", "cold"), ("step in early", "hi"), ("people decide", "ok"), box_w=155), "look where nobody looks"),
    ]
