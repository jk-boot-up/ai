"""The story of a change that felt good."""

from course import bars, flow, step

TITLE = "Evaluation"
SUBTITLE = "You have changed something, tried three questions, and it feels better. But is it? A feeling is not proof."
ABOUT = """
Whoever builds with models changes something every day: a sentence in the instructions, the model, the search. Each time, the question is whether it has become better. Without an exam, you are groping in the dark.

Here, you build such an exam by hand. You learn to tell progress from luck, to find what has become worse, and to choose a reliable examiner.
"""
WORDS = [("evaluation set", "fixed questions whose right answers are known"), ("paired comparison", "both versions answer the same questions"), ("significance", "how unlikely it is that it was only luck"), ("confidence interval", "between which two values the truth probably lies"), ("regression", "something that used to work, and has now become worse")]
CODE = ["sit", "misled", "only_one", "luck", "between", "by_subject", "exactly", "contains", "careful", "agrees", "best_of"]
CASES = [("Time for an exam with n questions", "O(n) calls", "O(n)", "O(n)"), ("Time to draw it again r times", "O(r · n)", "O(r · n)", "O(r · n)"), ("Questions needed to be sure", "a large difference: about 40", "a few hundred", "a tiny difference: many thousands")]
NOTE = "The two versions are simulated here, so that we know which one is really better. In real life, nobody knows that, and that is exactly why the exam is needed."
MISTAKES = [("Trying three questions and being happy", "Three questions say almost nothing"), ("Looking only at the average", "One subject can get much worse, while all the others are improving"), ("Always using the same exam", "After many attempts, you have chosen what fits the exam by chance. Keep a second one in the drawer.")]
USE = ["Before every change that customers will notice"]
AVOID = ["Never do without it. But begin small: thirty good questions today are better than a thousand next year."]
EXERCISES = [("Only the new version is right 12 times, and only the old one 11 times. Is it better?", "That cannot be said. With a coin, it would look very similar."), ("Why do questions that both get right not count?", "They say nothing about which one is better."), ("50 changes are tried in the same exam. Why is the best one suspicious?", "With so many attempts, one of them is lucky, even if none of them does anything.")]
SOURCES = ["McNemar, *Note on the Sampling Error of the Difference Between Correlated Proportions*, 1947; Efron and Tibshirani, *An Introduction to the Bootstrap*, 1993."]
HERO = 1


def steps():
    return [
        step("It feels better", "It feels better",
             """You have improved your help desk. You try four questions, three answers are good, and you are happy. But is it really better than before? We have built two versions of which we know the truth. The new one is really better. It is right in seventy-six percent of all cases, and the old one in seventy. Now both of them sit an exam. With only four questions, the exam does not show the progress in sixty-two percent of all cases! You might as well toss a coin. With forty questions, it still misleads us in every fifth case. Only with four hundred can we rely on
             it.""", bars([("4 questions", 62, "bad", "62%"), ("40 questions", 21, "hi", "21%"), ("400 questions", .5, "ok", "0%")], w=280, top=100, title="the exam does not show the progress"), "four questions are no better than a coin"),
        step("The same questions for both", "The same questions for both",
             """In a race, both runners start on the same track. So both versions get exactly the same thousand questions. The old one gets seventy percent, and the new one seventy-six. Now comes the trick. Most questions tell us nothing at all. Both can do them, or both cannot. Only those where one is right and the other one is wrong are interesting. The new version alone was right one hundred and fifty-three times. The old one alone, ninety-six times. Now we can look at only these. It is like a football match. What counts is the goals, and not the
             passes.""", bars([("only the new one", 153, "ok", "153"), ("only the old one", 96, "bad", "96")], w=280, title="right, while the other one was wrong"), "only the differences count"),
        step("Was it luck", "Was it only luck?",
             """One hundred and fifty-three to ninety-six. Could that be luck? Imagine that both were equally good. Then a coin would decide each time who is right. We toss this coin again and again, and look at how often such a large difference comes out. In only one of a thousand cases! So it was hardly luck. But if we had stopped after the first forty questions, a coin would have managed it in seventy-seven percent of all cases. We would have known nothing. We also say how large the progress is. It lies somewhere between three and nine
             points.""", dict(type="grid", rows=[["77%", "know nothing"], ["0.1%", "hardly luck"]], row_labels=["40 questions", "1,000 questions"], col_labels=["a coin does it, too", "so we"], cell_w=140, marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "ask what a coin would have done"),
        step("Where did it get worse", "Where did it get worse?",
             """So the new version is better, and we can celebrate. Stop! We take a look at the subjects one by one. With bills, it goes up from fifty-eight to seventy-eight percent. With delivery and with the account, it goes up as well. But with returns, it falls from seventy-nine to sixty-two! The average had hidden that from us. If somebody has one foot in ice water, and the other one in boiling water, then on average, they are fine. So always look at the parts. Perhaps you keep the new version, and first repair the returns.""",
             dict(type="grid", rows=[["58%", "78%"], ["71%", "85%"], ["79%", "62%"], ["72%", "79%"]], row_labels=["bills", "delivery", "returns", "account"], col_labels=["old", "new"], cell_w=100, marks={"0,1": "ok", "1,1": "ok", "2,1": "bad", "3,1": "ok"}), "the average hides the bad part"),
        step("Who marks the exam", "Who marks the exam?",
             """Somebody has to decide what is right. For a thousand answers, we want the computer to do that. But how? The right answer is: fourteen days. If we only accept exactly the same text, then you have fourteen days is wrong. That examiner agrees with a person in only six of twelve cases. If it is enough that the text occurs somewhere, then this is right as well: it is not fourteen days, but thirty. Seven out of twelve. Only careful rules, which understand numbers and notice the word not, agree with the person every time. So first examine the
             examiner.""", bars([("exactly the same", 6, "bad", "6 of 12"), ("contains it", 7, "bad", "7 of 12"), ("careful rules", 12, "ok", "12 of 12")], w=270, top=12, title="agrees with a person"), "first examine the examiner"),
        step("Tried too often", "Tried too often",
             """There is one last trap. You try fifty small changes, and take the one that does best in the exam. It gets seventy-eight percent, in place of seventy. Great? In our experiment, not one of these changes had any effect at all. They were all equally good. But if fifty people roll dice, one of them will be lucky. In a fresh exam, the winner gets seventy percent, just like all the others. So keep a second exam in the drawer. You take it out only at the very end, and only once. Whoever practises with it has given it
             away.""", bars([("in the old exam", 78, "bad", "78%"), ("in a fresh one", 70, "ok", "70%")], w=280, top=100, title="the best of 50 changes"), "among fifty, one is always lucky"),
        step("The same questions for both", "What to remember",
             """To sum up. A good feeling is not proof. Give both versions the same questions, and enough of them. Look only at where they differ, and ask what a coin would have done. Look at every subject, because the average hides a lot. Examine the examiner, and keep a second exam in the drawer. With this, you can improve something every day, and be sure that it really gets better. This is often what separates a good product from a bad one. In the next version, we use finished tools, and let a model mark the
             answers.""", flow(("the same exam", "cold"), ("luck or not?", "hi"), ("every subject", "hi"), ("decide", "ok"), box_w=125), "measure, and do not guess"),
    ]
