"""The story of the shop that plans its next test before it begins."""

from course import bars, flow, step

TITLE = "Statistics with SciPy"
SUBTITLE = "Is the new web page better? The same question in one line of code, and how many visitors it takes to answer it."
ABOUT = """
Shuffling cards showed what a test of two groups means. SciPy gives the same answer at once, without shuffling. That leaves time for the question that should come before every test: how
many people do I have to ask, so that I can find the answer at all?

The same planning helps when two AI models are compared. A test with too few examples cannot tell a good model from a lucky one.
"""
WORDS = [("Fisher's exact test", "compares two shares, such as buyers among visitors; the exact form of shuffling the cards"), ("Welch's t-test", "compares two averages, such as money spent"),
         ("power", "how often a test notices a difference that is really there; 80% is the habit"), ("effect size", "how large the difference is, no matter how sure we are of it"), ("sample size", "how many people, or examples, are in each group")]
CODE = ["compare_rates", "compare_amounts", "visitors_needed", "noticed"]
CASES = [("Time for shares, n visitors", "O(1) to count, then the test", "at most O(n)", "O(n), still far less than shuffling"), ("Time for amounts", "O(n)", "O(n)", "O(n)"), ("Space", "O(1)", "O(n)", "O(n)"),
         ("Visitors needed", "a large difference: 197", "6 more in a hundred: 490", "1 more in a hundred: 14,749")]
MISTAKES = [("Beginning a test without a plan", "Work out the number of visitors first, and stop when it is reached"), ("Saying \"there is no difference\" after a small test", "Say \"we could not find one\". With 100 visitors, a real difference is missed four times out of five."),
            ("Mixing up shares and amounts", "Yes or no: compare shares. Money, time or weight: compare averages."), ("Reporting only that a result is certain", "Give the size of the difference and its range too")]
USE = ["Any comparison of two groups at work", "Planning how much data to collect"]
AVOID = ["Visitors that influence each other, such as a family: these tests need independent people"]
EXERCISES = [("The difference you look for is half as large. How many more visitors do you need?", "About four times as many: the difference is squared in the formula."),
             ("Model A solves 80 of 100 tasks, model B 86 of 100. Is B better?", "Ask `compare_rates(80, 100, 86, 100)`. Luck alone does that often, so test with many more tasks."),
             ("Why is there a false alarm in about 5% of the tests, although the pages are the same?", "Because we drew the line at 5%. A stricter line means fewer false alarms, and more visitors.")]
SOURCES = ["Welch, *The Generalization of Student's Problem*, 1947.", "The shop is made up."]
HERO = 2


def steps():
    return [
        step("The same question, one line of code", "The shop is back",
             """The shop with the new web page is back. With the old page, ten of a hundred visitors bought something, and with the new page it was sixteen. We found out what luck can do by shuffling cards, five thousand times. It works, and it is easy to understand. But there is a tool that gives the answer in one line of code. It works out the share of all possible
             shuffles directly, without mixing a single card. For a hundred visitors it says twenty-nine percent. Our shuffling said about thirty. It is the same answer, because it is the same question.""",
             bars([("by shuffling", 28.9, "cold", "about 29%"), ("with the library", 29.3, "ok", "29.3%")], w=320, top=60, title="how often does luck do it?"), "two ways, one answer"),
        step("How many visitors are needed", "Ask this before you begin",
             """Now the boss wants to do it right. How many visitors do we need for a clear answer? That depends on how small the difference is that we want to find. Imagine two people. If one is a head taller, one look is enough. If the difference is a hair's breadth, you must measure very often. It is the same here. To notice a step from ten to twenty percent, about two hundred visitors for each page are
             enough. From ten to sixteen, it is almost five hundred. And from ten to eleven, it is nearly fifteen thousand! Half the difference needs about four times the visitors.""",
             bars([("10% to 20%", 197, "ok"), ("10% to 16%", 490, None), ("10% to 12%", 3839, "hi", "3,839"), ("10% to 11%", 14749, "bad", "14,749")], w=320), "visitors needed for each page"),
        step("Checking the plan", "Is the plan any good?",
             """Let us check the plan by playing it. In our little world, the new page really is better, ten against sixteen percent. We run a thousand tests, with four hundred and ninety visitors for each page. In about three quarters of them, the test notices the difference. That is close to the eighty percent we had planned for. Now the same with only a hundred visitors. The test notices it in fewer than one of five cases.
             So the first test of the shop was almost useless from the start. Even with a better page, it would mostly have said: we cannot tell. Finding nothing does not mean that there is nothing.""",
             bars([("100 visitors", 18, "bad", "18%"), ("490 visitors", 76, "ok", "76%")], w=330, top=100, title="how often is a real difference noticed?"), "a small test misses most of it"),
        step("Comparing amounts of money", "How much do they spend?",
             """The shop has one more question. Not only whether people buy, but how much they spend. Sixty baskets from the old page are worth thirty-nine euros on average, and sixty from the new page are worth forty-nine. An amount is not a yes or no, so we need another tool, one that compares two averages. It looks at how far the averages are apart, and at how much the single baskets differ from each other. The answer: about ten euros more, and the true difference
             lies probably between four and seventeen. Luck does that in fewer than one of a hundred cases.""", bars([("old page", 39, None, "39 euros"), ("new page", 49, "ok", "49 euros")], w=320, top=60), "the average basket"),
        step("Certain is not important", "Certain is not important",
             """One last warning. A very large shop tests with a million visitors for each page. The old page sells to ten point zero percent, and the new one to ten point one. Luck would do that in only two of a hundred cases, so people call the result significant. It sounds grand. But what does it mean? Out of a thousand visitors, one more buys something. Perhaps that is worth a lot to a giant shop, and perhaps it is not worth
             the work. With enough data, even the smallest difference becomes certain. So always ask two things: how sure are we, and how large is it?""", bars([("old page", 100, None, "100 of 1,000"), ("new page", 101, "hi", "101 of 1,000")], w=320, top=130), "certain, and still tiny"),
        step("How many visitors are needed", "What to remember",
             """To sum up. A library answers the question about luck in one line, and it means just what shuffling the cards means. For yes or no, compare shares. For money or time, compare averages. Before you begin, work out how many people you need. The smaller the difference, the more it takes, and half the difference needs four times as many. A small test that finds nothing proves nothing. And a
             result can be certain and still not matter.""", flow("plan: how many?", ("test", "hi"), ("how sure, and how large?", "ok")), "plan first, then test"),
    ]
