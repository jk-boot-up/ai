"""The story of two neighbours and one bank."""

from course import bars, flow, step

TITLE = "Fairness"
SUBTITLE = "Two people pay back their debts equally reliably. One of them gets the loan, and the other one does not. Nobody has told the model to do that."
ABOUT = """
A bank lets a model decide on loans. It has learned from the decisions of its clerks, and with them, it has also learned their prejudices. Leaving out the group does not help, as you will see.

Here, you measure what is unfair, look for the cause, and compare several remedies. You also see that fairness can be measured in different ways, and that somebody has to decide which one should count.
"""
WORDS = [("bias", "a model is systematically worse or stricter towards one group"), ("proxy", "a column that gives the group away, such as the postcode"), ("equal opportunity", "good payers have the same chance in all groups"), ("demographic parity", "in all groups, the same share gets a loan"), ("audit", "measuring for each group separately")]
CODE = ["people", "old_decisions", "Clerk", "Clerk.learn", "audit", "fair_limits", "profit"]
CASES = [("Time to learn, n people, c columns, r rounds", "O(r · n · c)", "the same", "the same"), ("Time to measure g groups", "O(n · g)", "O(n · g)", "O(n · g)"), ("Space", "O(n · c)", "O(n · c)", "O(n · c)")]
NOTE = "Hill and valley are invented, and so are all the people. In real life, it is about origin, gender or age, and in many countries, the law forbids treating people differently for that. Separate limits for groups can also be forbidden. Ask somebody who knows the law."
MISTAKES = [("Simply deleting the column with the group", "Other columns, such as the postcode, give it away"), ("Only looking at how many are right in total", "A large group can hide the fact that a small one is treated badly"), ("Believing that a computer is neutral", "It repeats what people have done before")]
USE = ["Whenever a model decides on people: loans, jobs, flats, insurance"]
AVOID = ["Do not let a model decide on its own if a person's life depends on it. Somebody has to be able to object."]
EXERCISES = [("Of 100 good payers in the valley, 38 get a loan. How many are turned down although they would pay back?", "62."), ("Why does the model know the group, although the column is missing?", "The street gives it away, because almost only valley people live there."), ("Can everybody have the same chance, and the same share of loans that are paid back?", "Often not both at once, if the groups differ. Then people have to decide what matters more.")]
SOURCES = ["Hardt and others, *Equality of Opportunity in Supervised Learning*, 2016; Obermeyer and others, *Dissecting Racial Bias in an Algorithm Used to Manage the Health of Populations*, 2019."]
HERO = 2


def steps():
    return [
        step("Two parts of a town", "Two parts of a town",
             """In a town, there is a hill, and there is a valley. Anna lives on the hill, and Ben in the valley. Both of them want to borrow money for a small shop. Both are careful with money, and both would pay it back. Let us look at the whole town. On the hill, fifty-seven out of a hundred people pay back their loans, and in the valley, it is fifty-six. So there is practically no difference. But many people in the valley have their savings at a small bank that sends no reports. On paper, they look poorer than they are. Keep that in
             mind.""", bars([("hill", 57, "cold", "57%"), ("valley", 56, "cold", "56%")], w=280, top=100, title="pay back their loan"), "both parts pay back equally often"),
        step("Learned from old decisions", "Learned from old decisions",
             """The bank wants to save time, and lets a model decide. What does it learn from? From twenty thousand old decisions, made by its clerks. That sounds sensible. But the clerks had always trusted the valley a little less. The model does not ask whether that was right. It copies it. Now we measure separately. Of those people on the hill who would pay back, seventy-three percent get a loan. In the valley, it is only thirty-eight percent. So Anna will probably get her shop, and Ben will not. Nobody has programmed that. The model has only been a good
             pupil.""", bars([("good payers, hill", 73, "ok", "73%"), ("good payers, valley", 38, "bad", "38%")], w=260, top=100, title="get a loan"), "a good pupil of bad teachers"),
        step("Just leave out the group", "Just leave out the group?",
             """That is easy to solve, you might say. We simply do not tell the model where somebody comes from. So we delete this column, and train again. The result: seventy-two percent on the hill, and forty percent in the valley. Nearly nothing has changed! How is that possible? The model still knows the street. And from the street, you can tell quite well whether somebody lives in the valley. It is like covering a name on an envelope, but leaving the address. Closing your eyes does not make you fair. On the contrary, now you do not even notice it any
             more.""", dict(type="grid", rows=[["73%", "38%"], ["72%", "40%"]], row_labels=["with the group", "without it"], col_labels=["hill", "valley"], cell_w=110, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "bad"}), "the street gives it away"),
        step("Ask the right question", "Ask the right question",
             """Where does the mistake really lie? We have asked: what would the clerk have decided? But what we want to know is something else: will this person pay back? So we train again, this time with what really happened. And this time, the model may know the group. That sounds wrong, but now it can learn that the savings from the valley are written down too low. The result: sixty-seven percent on the hill, and sixty-seven percent in the valley. The gap has gone! The most important decision was not a formula. It was the question that we
             asked.""", flow(("what did the clerk say?", "bad"), ("did they pay back?", "ok"), box_w=190), "a different question gives a different answer"),
        step("The same chance for good payers", "The same chance for good payers",
             """In some countries, a bank must not use the group at all for its decision. What then? One idea is to set the bar at a different height, so that good payers have the same chance everywhere. We choose seventy-five percent, and both parts get exactly this. But in order to set the bar, you have to know the group again, and in some places, that is forbidden, too. There are also people who find something else fair, for example that each part gets the same share of loans. You often cannot have everything at the same time. So this is not a question for a computer, but for all of
             us.""", bars([("hill", 75, "ok", "75%"), ("valley", 75, "ok", "75%")], w=280, top=100, title="good payers who get a loan"), "somebody has to decide what is fair"),
        step("What does it cost", "What does fairness cost?",
             """Surely fairness is expensive for the bank? We work it out. A loan that is paid back brings in one, and a lost one costs two. The unfair copy of the clerks earns about sixteen with a hundred people. The model with the right question earns more, almost eighteen! That makes sense. The bank had turned away good customers in the valley, only because it did not know them. With the separate bars, it earns fifteen, a little less, because it also lends more money. So fairness sometimes costs something, and sometimes, it even pays
             off.""", bars([("copy of the clerks", 16.2, "bad", "16.2"), ("the right question", 17.6, "ok", "17.6"), ("the same chance", 15.3, "hi", "15.3")], w=260, title="earned with a hundred people"), "turning away good customers is expensive"),
        step("Just leave out the group", "What to remember",
             """To sum up. A model learns from people, and that includes their prejudices. Deleting the group does not help, because other columns give it away. So measure for each group separately, and look above all at those who deserve a yes, but get a no. Ask yourself what the model has really learned from. And remember that there are several kinds of fairness, and that people have to choose. But even with a fair model, Ben may be turned down one day. Then he will want to know why, and he has a right to an answer. That is our next
             topic.""", flow(("measure each group", "cold"), ("find the cause", "hi"), ("people decide", "ok"), box_w=155), "closing your eyes does not make you fair"),
    ]
