"""The story of a bank clerk who can check fifty payments a day."""

from course import bars, flow, step

TITLE = "Anomaly Detection with scikit-learn"
SUBTITLE = "Five thousand payments, twenty-five thefts, and one clerk who can only check fifty."
ABOUT = """
In real life, the odd ones are rare, and nobody has time to look at everything. So the question is not whether a payment is a theft. It is: which fifty should a person look at first?

This project compares a simple rule with two methods from the library, and measures them in the way that matters to the clerk.
"""
WORDS = [("isolation forest", "random cuts; whoever is quickly alone is odd"), ("local outlier factor", "compares how crowded it is around a point with how crowded it is around its neighbours"), ("average precision", "1 if all thefts are at the top of the list"), ("base rate", "how common the thing is at all, here one in two hundred")]
CODE = ["forest", "lonely", "only_amount", "found", "quality"]
CASES = [("Time, forest, n rows, t trees", "O(t · n)", "O(t · n · log s), with samples of s", "O(t · n · log s)"), ("Time, neighbours", "O(n log n)", "O(n log n)", "O(n²) with many columns"), ("Space", "O(t · s)", "O(t · s)", "O(n) for the neighbours")]
MISTAKES = [("Being proud of 99.5% right", "Whoever never finds a theft gets that as well. Count the thefts that were found."), ("One rule for one column", "The thief does not have to spend much. Look at everything together."), ("Letting the machine block the card alone", "Most odd payments are honest. Let a person look, or ask the customer.")]
USE = ["Making a short list for a person to check"]
AVOID = ["When many thefts are known: learn from them directly, for example with boosting"]
EXERCISES = [("The clerk checks 100 in place of 50. How many more thefts are found?", "None here: 19 in both cases. The rest look like ordinary payments."), ("Why are six thefts never near the top?", "They have an ordinary hour, amount and distance. With these four columns, nobody can see them."), ("What would help to find them?", "Another column, such as the kind of shop or the country.")]
SOURCES = ["Liu, Ting and Zhou, *Isolation Forest*, 2008; Breunig and others, *LOF*, 2000.", "The payments are made up."]
HERO = 1


def steps():
    return [
        step("Five thousand payments", "A needle in a haystack",
             """A clerk works in a bank. Every day, five thousand payments come in, and about twenty-five of them are thefts. That is one in two hundred. Somebody offers her a program that is right in ninety-nine point five percent of all cases. That sounds fantastic! But the program is very simple. It always says that everything is fine. It has never found a single theft. When something is so rare, the share of right answers tells you nothing at all.""",
             bars([("honest", 5000, "cold", "5,000"), ("thefts", 25, "bad", "25")], w=320), "one theft in two hundred payments"),
        step("The clerk checks fifty", "Which fifty?",
             """The clerk can look closely at fifty payments a day. So she needs a list with the oddest ones at the top. The simple rule is to take the largest amounts. It finds two of twenty-five thefts, because clever thieves do not take much. The forest with its random cuts looks at four things together: the hour, the amount, the distance from home, and how many payments there were in the last hour. It finds nineteen. A second method compares each payment with its neighbours, and finds
             twenty.""", bars([("only the amount", 2, "bad", "2 of 25"), ("neighbours", 20, "ok", "20 of 25"), ("forest", 19, "ok", "19 of 25")], w=300, top=25), "thefts found with fifty checks"),
        step("Check more, find more", "How long should the list be?",
             """How many should she check? The first ten on the list are all thefts. What a start! Among the first twenty-five, there are fifteen. With fifty checks, she finds nineteen. But then hardly anything comes. She could check two hundred and fifty, and would find only two more. Nine out of ten checks would be wasted, and nine honest customers would be bothered for each thief. So the list should be about as long as it is worth the
             work.""", dict(type="chart", x=(0, 260), y=(0, 26), xlabel="payments checked", ylabel="thefts found", lines=[([(0, 0), (10, 10), (25, 15), (50, 19), (100, 19), (250, 21)], "ok")], points=[(10, 10, "ok"), (25, 15, "ok"), (50, 19, "hi"), (100, 19, "ok"), (250, 21, "ok")]), "steep at first, and then almost flat"),
        step("Why this one?", "Why this one?",
             """The clerk has to call the customer, so she wants to know why. The oddest payment was made at about a quarter to three at night. It was ninety-five, more than nearly all others. It happened more than twenty kilometres from home, and there had been three others within one hour. None of that is forbidden. Each of these things happens now and then. But all four of them together? If you give somebody a warning, always give the reason as well. Then people can judge for themselves.""",
             flow(("at night", "bad"), ("95 spent", "hi"), ("far from home", "hi"), ("three in an hour", "bad"), box_w=140), "each is harmless, but not all together"),
        step("The whole list", "Some thefts stay hidden",
             """Six thefts are not found, and that is no mistake of the method. They were made in the afternoon, close to home, and with a normal amount. With these four numbers, nobody can tell them from honest payments, not even the clerk. No method can find what is not in the data. What would help is new information: what kind of shop was it, or was the card really there? Often a new column is worth more than a cleverer
             program.""", bars([("only the amount", .03, "bad", "0.03"), ("neighbours", .72, "ok", "0.72"), ("forest", .69, "ok", "0.69")], w=300, top=1, title="quality of the whole list"), "good, but never perfect"),
        step("The clerk checks fifty", "What to remember",
             """To sum up. When something is very rare, do not count right answers, count what you have found. Let the machine sort, and let people decide. A forest of random cuts and a look at the neighbours both make good lists, and need no examples of theft. Make the list as long as it is worth the work. Say why something is odd. And if some cases stay hidden, look for better information, and not only for a better
             method.""", flow(("5,000 payments", "cold"), ("a short list", "hi"), ("a person decides", "ok"), box_w=170), "the machine sorts, a person decides"),
    ]
