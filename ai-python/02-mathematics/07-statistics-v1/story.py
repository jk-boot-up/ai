"""The story of a new web page that may only have been lucky."""

from course import bars, flow, step

TITLE = "Statistics by Shuffling"
SUBTITLE = "The new web page sells more than the old one. Is it better, or was it luck? Shuffle the cards, and count."
ABOUT = """
You change something, and the numbers get better. Did the change do it, or was it luck? This is the most important question whenever two things are compared: two web pages, two medicines, or two AI models.

There is a way to answer it that needs no formula at all. Pretend that there is no difference, shuffle the results like cards, and see how often luck alone does as well.
"""
WORDS = [("A/B test", "show one version to some people and the other version to others, and compare"), ("p-value", "how often luck alone would give a difference at least this large"), ("significant", "luck alone would rarely do it, by habit in fewer than 5 of 100 cases. It does not mean important."),
         ("confidence interval", "the range in which the true difference probably lies"), ("bootstrap", "draw again from your own data, with putting back, to see how much a result varies")]
CODE = ["rate", "lucky_share", "likely_range"]
CASES = [("Time for n visitors and r rounds", "O(n · r)", "O(n · r)", "O(n · r), slow for millions of visitors"), ("Space", "O(n)", "O(n)", "O(n + r)"), ("The answer", "large difference, many visitors: clear", "a hint, and the need for more visitors", "many comparisons at once: something always looks good by luck")]
MISTAKES = [("Stopping the test at the moment when it looks good", "Decide before how many visitors you will wait for"), ("Trying twenty changes and reporting the one that worked", "One in twenty looks good by luck. Test that one again."),
            ("Reading 5% as \"the chance that the pages are the same\"", "It is the chance of such a result if they were the same"), ("Being happy about a significant difference of nothing", "Look at the size of the difference too")]
USE = ["Comparing two groups of any kind, when you want to understand what happens"]
AVOID = ["Very large data, where the formulas of a library give the same answer at once"]
EXERCISES = [("Why do we count differences in both directions?", "Because we would also have been surprised if the new page had been much worse."),
             ("All 100 visitors of the new page came on Saturday, those of the old page on Monday. What is wrong?", "The days may differ, not the pages. Give each visitor a page by chance, at the same time."),
             ("With 500 visitors each, the range is from +2 to +10. Should the shop change the page?", "Probably yes: no difference is not in the range. Even the low end is a gain, if the change is cheap.")]
SOURCES = ["Fisher, *The Design of Experiments*, 1935.", "Efron, *Bootstrap Methods*, 1979.", "The shop is made up."]
HERO = 1


def steps():
    return [
        step("The new page sells more", "Sixteen is more than ten",
             """A shop on the internet has made its page new. To find out whether it is better, they show the old page to a hundred visitors, and the new page to another hundred. With the old page, ten people buy something. With the new one, sixteen do. The boss is delighted: sixty percent more! But one person in the team asks quietly: could that not simply be luck? If you throw a coin ten times, you do not always get
             five heads either. How can we find out, without believing the boss, and without believing the doubter?""", bars([("old page", 10, None, "10 of 100"), ("new page", 16, "hi", "16 of 100")], w=320, top=20), "more, but is it better?"),
        step("Could it be luck", "Shuffle the cards",
             """Here is a beautiful idea. Pretend that the two pages are equally good. Then it does not matter which page a visitor saw. So write each visitor on a card, bought or did not buy. Two hundred cards, and on twenty-six of them it says: bought. Mix them well, and deal two piles of a hundred. Now the piles differ only by luck. Is the difference six or more? Make a note, mix again, and deal again. After five thousand rounds
             we count. In about thirty percent of all rounds, pure luck gave a difference as large as ours. That is almost every third time! So the boss should not celebrate yet.""",
             flow("200 cards", ("mix, deal two piles", "hi"), ("difference 6 or more?", "ok"), back="5,000 times"), "luck does it in 30 of 100 rounds"),
        step("The true difference", "What we do know",
             """That does not mean that the new page is not better. It only means that we cannot be sure. What do we know? We can work out a range. We draw a hundred visitors again and again from our own data, and look how much the difference changes. In ninety-five of a hundred cases, it lies between minus three and plus fifteen. So the new page may bring fifteen buyers more, or it may even lose three. No difference at all is possible too. This is
             an honest answer: with so few visitors, almost everything is still open.""", dict(type="chart", x=(-10, 20), y=(0, 2), h=130, yticks=[], segments=[(-3, 1, 15, 1, "hi")], points=[(6, 1, "ok", "seen: +6"), (-3, 1, "hi", "-3"), (15, 1, "hi", "+15")], lines=[([(0, 0), (0, 2)], "bad", "no difference")],
             xlabel="more buyers in a hundred"), "from minus 3 to plus 15"),
        step("The same with more visitors", "More visitors, a clearer answer",
             """What helps is more visitors. Let us say that it stays at ten and sixteen percent, but with five hundred people for each page. Now luck gives such a difference in only one round of a hundred. The range goes from plus two to plus ten, and zero is no longer in it. With two thousand visitors each, luck practically never does it, and the range is narrow, from four to eight. The difference was the same all the time. What grew is how sure we are. By habit, people say that
             a result counts when luck does it in fewer than five of a hundred cases.""", bars([("100 visitors each", 28.9, "bad", "luck does it in 29%"), ("500 visitors each", 1.0, "hi", "1%"), ("2,000 visitors each", 0, "ok", "practically never")], w=300), "the same difference, more and more certain"),
        step("Looking too often", "The trap of looking too often",
             """Now for a trap that even experts fall into. We take a hundred pairs of pages, and in every pair the two pages are really the same. We test them all. Still, a few of them look different, by luck alone. In our demo it is two. In general it is up to five of a hundred, because that is where we have drawn the line. So if somebody tries out twenty ideas, and tells you proudly about the one that worked, be careful. One in twenty works by luck. Test that one
             idea again, with new visitors.""", dict(type="grid", rows=[["x" if (r, c) in {(2, 7), (6, 3)} else "" for c in range(10)] for r in range(10)], cell_w=30, cell_h=30, marks={"2,7": "bad", "6,3": "bad"}), "100 pairs that are the same, and 2 false alarms"),
        step("Could it be luck", "What to remember",
             """To sum up. When one thing looks better than another, ask how often luck alone would do that. Pretend that there is no difference, shuffle the results like cards, and count. Give not only the difference, but the range in which it probably lies. More data does not make the difference larger, it makes you more certain. And if you look at enough things, one of them will always look good by luck. Later in this course, we compare AI models in the same way.""",
             flow("pretend: no difference", ("shuffle and count", "hi"), ("luck or not?", "ok")), "how often would luck do it?"),
    ]
