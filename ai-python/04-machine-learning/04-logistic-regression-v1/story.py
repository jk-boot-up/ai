"""The story of a telephone company whose customers run away."""

import math

from course import bars, curve, flow, step

TITLE = "Logistic Regression"
SUBTITLE = "Will this customer leave? A sum of what is known is bent into a chance between zero and one."
ABOUT = """
Many questions want a yes or a no. Will the customer leave? Is this mail spam? Logistic regression answers with a chance, and leaves the decision to you.

It is linear regression with one small bend at the end. This bend, and the loss that goes with it, are exactly what sits at the end of nearly every neural network that chooses between two answers.
"""
WORDS = [("sigmoid", "the curve that turns any number into one between 0 and 1"), ("classification", "the answer is a kind, such as leaves or stays, and not an amount"), ("log loss, or cross-entropy", "the average surprise at what really happened"), ("threshold, or limit", "from which chance on you act"), ("odds", "chance for, divided by chance against")]
CODE = ["squash", "Leaving"]
CASES = [("Time to learn, n customers, k facts, s steps", "O(s · n · k)", "O(s · n · k)", "O(s · n · k)"), ("Time for one answer", "O(k)", "O(k)", "O(k)"), ("Space", "O(k)", "O(k)", "O(n · k)"), ("Quality", "one straight border divides the kinds", "a good first model", "the kinds are wrapped around each other")]
NOTE = "The slope of this loss is very simple: the mistake, chance minus truth, times what is known. The same formula as in linear regression."
MISTAKES = [("Using a plain line for yes and no", "It says things like 130% or -20%"), ("Always deciding at 50%", "If a call costs little and a lost customer costs a lot, call from 20% on"), ("Reading 0.7 as \"yes\"", "Three of ten such customers stay. It is a chance, not a verdict."), ("Computing e to the power of 1000", "The number is too large for the computer. The code treats both sides of zero separately.")]
USE = ["Yes or no, with a chance that people can understand", "As the simplest model that others have to beat"]
AVOID = ["When facts only matter in combination: use trees, or a neural network"]
EXERCISES = [("A customer has 2 complaints and 4 years. What is the sum, and roughly the chance?", "1.20 · 2 - 0.51 · 4 - 0.16 = 0.2, so about 55%."), ("How many years make up for one complaint?", "1.20 / 0.51, so a little more than two years."), ("Why does learning begin with a surprise of 0.693?", "All chances are one half then, and the natural logarithm of 2 is 0.693: the surprise of a coin.")]
SOURCES = ["Cox, *The Regression Analysis of Binary Sequences*, 1958.", "The customers are made up."]
HERO = 1


def squash(z):
    return 1 / (1 + math.exp(-z))


def s_curve(points=(), extra=()):
    return dict(type="chart", x=(-6, 6), y=(0, 1), xlabel="the sum of what speaks for leaving", ylabel="chance to leave", lines=[(curve(squash, -6, 6), "cold"), *extra], points=list(points))


def steps():
    return [
        step("Three hundred customers", "Who will leave?",
             """A telephone company loses customers, and wants to call them before they go. It knows two things about each one: how often they have complained this year, and for how many years they have been a customer. For three hundred people, it also knows how it ended. One had six complaints, and left. Another had one complaint and had been there for almost six years, and stayed. We want to learn from that. But this time, the answer is not a price. It is a yes or a no. Leaves, or
             stays.""", dict(type="grid", rows=[["1", "5.7", "stayed"], ["6", "7.6", "left"], ["2", "1.2", "left"], ["6", "4.5", "left"]], col_labels=["complaints", "years", "what happened"], cell_w=120, marks={"0,2": "ok", "1,2": "bad", "2,2": "bad", "3,2": "bad"}), "four of three hundred customers"),
        step("From any number to a chance", "Bend the line",
             """We could draw a straight line again: every complaint adds something, every year takes something away. But then a very angry customer gets one hundred and thirty percent, and a very loyal one gets minus twenty. That makes no sense. So we bend the line. We push the sum through a curve that looks like a flat letter S. A very large number becomes nearly one. A very small number becomes nearly zero. And zero becomes exactly one half. Whatever goes in, a chance comes out. This curve is called the
             sigmoid.""", s_curve([(-5, squash(-5), "ok", ""), (-1, squash(-1), "hi", "0.27"), (0, .5, "hi", "0.50"), (1, squash(1), "hi", "0.73"), (5, squash(5), "bad", "")]), "any number goes in, a chance comes out"),
        step("Learning", "Learning means being less surprised",
             """How does the model learn its numbers? In the beginning, it knows nothing, and says one half for everybody. Then we look at what really happened. If it said ninety percent, and the customer left, the surprise is small. If it said ten percent, and the customer left, the surprise is large. The average surprise is our loss. We feel the slope, and take small steps downhill. The surprise falls from zero point six nine, which is that of a coin, to zero point three seven. The step itself is simple. Mistake times what
             is known: the larger the mistake, the more a number moves.""", bars([("at the start", .693, "bad", "0.693"), ("after 10 steps", .452, None, "0.452"), ("after 100 steps", .370, "hi", "0.370"), ("at the end", .368, "ok", "0.368")], w=320, title="average surprise"), "less and less surprised"),
        step("Three customers", "Three customers",
             """At the end, the model has three numbers. Each complaint adds one point two. Each year takes away a half. And there is a small start value. Now three customers come in. The first one has five complaints, and has been there for only one year. She is almost certainly gone. The next one has three complaints and five years: seventy percent. The third one has no complaints and eight years: one percent. Notice what the model says about the one in the middle. Not: he leaves. But: of ten people like him,
             about seven leave.""", bars([("5 complaints, 1 year", 100, "bad", "nearly 100%"), ("3 complaints, 5 years", 70, "hi", "70%"), ("no complaints, 8 years", 1, "ok", "1%")], w=300), "a chance for each customer"),
        step("How good is it", "How good is it?",
             """We test it on a thousand new customers. It is right for eighty-three percent of them. Is that good? Compare it with the simplest answer. If you always say that everybody leaves, you are right in fifty-seven percent. So the model has really learned something. And there is another question, which is asked too rarely: are its chances honest? We take all customers to whom it gave more than ninety percent. How many of them have left? Ninety-five percent. So when it says that it is sure, you can believe
             it.""", bars([("always: leaves", 57, None, "57%"), ("the model", 83, "ok", "83%")], w=330, top=100), "right on 1,000 new customers"),
        step("Whom to call", "The decision is yours",
             """Now, whom should the company call? The model does not decide that. You could call everybody above fifty percent. That makes about six hundred calls, and reaches five hundred of the people who want to leave. Or you begin at twenty percent. That is about one hundred and seventy calls more, and you reach fifty people more. Is that worth it? It depends on what a call costs, and on what a lost customer costs. A model gives you a chance. What you do with it is a matter of money, and sometimes of
             fairness.""", bars([("above 50%", 502, "hi", "604 calls, 502 reached"), ("above 20%", 552, "ok", "772 calls, 552 reached")], w=250, top=620), "of 573 customers who wanted to leave"),
        step("From any number to a chance", "What to remember",
             """To sum up. For a question with yes or no, add up what speaks for it and against it, and bend the sum into a chance between zero and one. The model learns by becoming less surprised at what really happened. Its answer is a chance, and not a verdict. Compare it with the simplest answer, and check whether its chances are honest. Where you draw the line between yes and no is up to you. Remember this little curve. A neuron in a neural network will do almost exactly the
             same.""", flow(("add up", "cold"), ("bend", "hi"), ("a chance", "ok")), "a sum, a bend, a chance"),
    ]
