"""The story of the telephone company, now with three possible endings."""

from course import bars, flow, step

TITLE = "Logistic Regression with scikit-learn"
SUBTITLE = "Stays, changes the plan, or leaves: one chance for each answer, and a check whether the chances are honest."
ABOUT = """
Life rarely has only two answers. With three or three thousand of them, the model works out one number for each, and turns all these numbers into chances that add up to one. This step is called softmax, and it is the very last step in every language model: there, the answers are the next
words.

This project also checks something that is often forgotten: when the model says 70%, does it happen in 70% of the cases?
"""
WORDS = [("softmax", "turns one number for each answer into chances that add up to 1"), ("multiclass", "more than two possible answers"), ("logit", "the number before softmax"), ("calibration", "how honest the chances are: does 70% happen in 70 of 100 cases?")]
CODE = ["model", "softmax", "honesty"]
CASES = [("Time for one answer, k facts and c answers", "O(k · c)", "O(k · c)", "O(k · c)"), ("Time to learn", "a few dozen rounds", "O(rounds · n · k · c)", "without a common scale: many rounds, and a warning"), ("Space", "O(k · c)", "O(k · c)", "O(n · k)")]
MISTAKES = [("Reading the warning \"did not converge\" and moving on", "Bring the columns to one scale, or allow more rounds"), ("Numbering the answers and predicting the number", "Leaves is not three times stays. The answers are kinds, not amounts."), ("Trusting chances without a check", "Some models are far too sure of themselves. Compare what they say with what happens.")]
USE = ["Several kinds of answers, and chances that people will act on"]
AVOID = ["Several answers can be true at once: then use one yes or no model for each"]
EXERCISES = [("What does softmax make of three equal numbers?", "One third for each."), ("What happens to the chances if you add 10 to all three numbers?", "Nothing. Only the differences count."), ("The model is right in 68% of the cases. Why not more?", "The customers themselves are partly unpredictable. Even the rule that made the data would not be much better.")]
SOURCES = ["Bridle, *Probabilistic Interpretation of Feedforward Classification Network Outputs*, 1990, gave softmax its name."]
HERO = 1


def three(values, title):
    return bars([("stays", values[0], "ok", f"{values[0]}%"), ("changes the plan", values[1], "hi", f"{values[1]}%"), ("leaves", values[2], "bad", f"{values[2]}%")], w=300, top=100, title=title)


def steps():
    return [
        step("Three things can happen", "Three things can happen",
             """The telephone company is back, and it has looked more closely. Customers do not only stay or leave. Some of them change to a cheaper plan. So now there are three answers. About a third stay, about a fifth change the plan, and almost a half leave. And there is one more fact about each customer: how high the monthly bill is. Somebody with a high bill may want a cheaper plan. Somebody with many complaints wants to be gone. How do we build a model that can choose between
             three?""", three([34, 21, 45], "what customers do"), "three possible endings"),
        step("One chance for each answer", "A little contest",
             """The idea is a contest. For each of the three answers, the model adds up what speaks for it. The three sums are then turned into three chances. Take a customer with one complaint, eight years, and a bill of sixty-five euros. High bill, few complaints: seventy-eight percent say that he will change the plan. Another one has six complaints, after only one year. Ninety-nine percent: she leaves. And one without complaints and with a small bill stays, with eighty-one
             percent.""", three([21, 78, 1], "1 complaint, 8 years, a bill of 65"), "one chance for each answer"),
        step("The chances add up to one", "From numbers to chances",
             """How do three numbers become three chances? This step is called softmax, and it is worth remembering. First, each number is made positive, in such a way that larger ones grow much more than smaller ones. Then each one is divided by the sum of all. So they add up to one. For one customer, the three numbers are minus zero point two, minus zero point two, and zero point four. That becomes about a quarter, a quarter, and a half. The largest number wins, but the others still have a chance. When a language model
             picks its next word, it does exactly this, only with many thousands of answers.""", dict(type="grid", rows=[["-0.2", "-0.2", "0.4"], ["0.26", "0.27", "0.47"]], row_labels=["numbers", "chances"], col_labels=["stays", "changes", "leaves"], cell_w=92, marks={"1,0": "ok", "1,1": "ok", "1,2": "hi"}), "the chances add up to one"),
        step("How good is it", "Sixty-eight percent",
             """On two thousand new customers, the model is right in sixty-eight percent of the cases. That does not sound like much. But remember the yardstick: whoever always says leaves is right in forty-four percent. With three answers, everything is harder than with two. And people are not machines. Two customers with the same facts can decide differently. So nobody could reach one hundred percent here, not even with a perfect model.""",
             bars([("always: leaves", 44, None, "44%"), ("the model", 68, "ok", "68%")], w=330, top=100), "right on 2,000 new customers"),
        step("Are the chances honest", "Are the chances honest?",
             """A weather man says: seventy percent rain. How do you check whether he is honest? You collect all the days on which he said seventy, and count how often it rained. We do the same. The model gave about two hundred and fifty customers a chance of around seventy-one percent to leave. Sixty-nine percent of them have left. Where it said ninety-two, it was ninety-two. Where it said seven, it was seven. So its chances are honest, and you can calculate with them. Many modern networks are worse at
             this. They like to be too sure.""", dict(type="chart", x=(0, 100), y=(0, 100), w=430, h=400, xlabel="the model said, in percent", ylabel="it happened, in percent", lines=[([(0, 0), (100, 100)], "muted", "perfectly honest")], points=[(7, 7, "ok"), (29, 26, "ok"), (50, 52, "ok"), (71, 69, "ok"), (92, 92, "ok")]), "what was said, and what happened"),
        step("The chances add up to one", "What to remember",
             """To sum up. With several answers, the model works out one number for each, and softmax turns them into chances that add up to one. The largest one wins, but the others are worth a look. Compare with the simplest answer before you judge a mark. And check whether the chances are honest: when it says seventy percent, it should happen in about seventy of a hundred cases. Softmax will come back at the end of every neural network in this course.""",
             flow(("one number for each answer", "cold"), ("softmax", "hi"), ("chances that add up to 1", "ok"), box_w=220), "numbers in, chances out"),
    ]
