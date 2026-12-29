"""The story of a wine merchant and thirteen measurements."""

from course import bars, flow, step

TITLE = "Random Forest with scikit-learn"
SUBTITLE = "From which grower is this bottle? A hundred trees taste thirteen measurements and vote."
ABOUT = """
A laboratory has measured 178 bottles from three growers. One tree is right with 88% of them, a forest with 97%, and nobody had to choose any settings.

The project also shows how steady a forest is when only the luck changes, how it examines itself, and how to ask it which measurements really matter.
"""
WORDS = [("`n_estimators`", "how many trees there are"), ("`oob_score`", "the free exam: each bottle is judged by the trees that have not seen it"), ("permutation importance", "how much worse the marks get when one column is mixed up"), ("impurity importance", "how much a column has helped while the trees were growing; it can flatter columns with many different values")]
CODE = ["forest", "spread", "importance", "with_noise"]
CASES = [("Time to learn, t trees, n rows, k columns", "O(t · √k · n log n)", "O(t · √k · n log² n)", "O(t · √k · n²)"), ("Time for one answer", "O(t)", "O(t · log n)", "O(t · n)"), ("Space", "O(t · n)", "O(t · n)", "O(t · n)")]
MISTAKES = [("Reading `feature_importances_` as the truth", "It is measured on known examples. Mix up columns on new examples in place of that."), ("Two columns that say the same", "Mixing up one of them hurts little, because the other steps in. Look at such columns together."), ("Hundreds of full trees for millions of rows", "Set `max_samples` or `min_samples_leaf`, or the forest fills the memory")]
USE = ["A first strong model for any table", "Finding out which columns are worth measuring"]
AVOID = ["Answers in a thousandth of a second on a tiny device"]
EXERCISES = [("Why is a mark of 100% on 54 bottles no proof that the forest is perfect?", "The exam is small. The cross-validation over all bottles says 97%."), ("The laboratory wants to save money and measure only three things. Which?", "Color intensity and proline first, then one of the others. Test it with a forest that only sees these three."), ("What happens with 1,000 trees?", "The marks stay the same, and it takes ten times as long.")]
SOURCES = ["The wines come with scikit-learn: *Wine* data set by Aeberhard and Forina, 1991, UCI repository, licence CC BY 4.0."]
HERO = 1


def steps():
    return [
        step("Wines from three growers", "A bottle without a label",
             """A wine merchant finds some bottles without labels in his cellar. He knows that they come from one of three growers, who live in the same region. But from which one? A laboratory has measured one hundred and seventy-eight bottles for him. For each, there are thirteen numbers: the alcohol, the acid, the strength of the colour, and so on. No single number gives the answer. The strongest wine of one grower may be like the weakest of another. So we need something that looks at many things
             together.""", bars([("first grower", 59, "hi", "59 bottles"), ("second grower", 71, "cold", "71 bottles"), ("third grower", 48, "ok", "48 bottles")], w=320), "178 bottles, 13 measurements each"),
        step("One tree and a forest", "One tree against a hundred",
             """First we let one single tree try. It is right with eighty-eight percent of the bottles. Then we plant a hundred trees, in one line of code, and do not choose any settings. Ninety-seven percent! And it is not a lucky draw. We repeat everything with other random numbers, so that each tree sees other bottles. The result stays between ninety-six and ninety-eight percent. The forest is made of chance, and still you can rely on it. A single throw of a die is a surprise, but the average of a hundred throws is
             not.""", bars([("one tree", 88, None, "88%"), ("100 trees", 97, "ok", "97%")], w=330, top=100), "without choosing any settings"),
        step("How many trees", "How many trees are enough?",
             """How many trees do we need? With one, it is eighty-eight percent, with five already ninety-six. After twenty-five, almost nothing happens any more. A hundred trees are neither better nor worse, just a bit steadier. More trees never do harm, they only cost time. So here you do not have to search for the best number. Take a hundred, and be content. The library can grow the trees at the same time, because no tree needs to know anything about the others.""",
             bars([("1 tree", 88, None, "88%"), ("5 trees", 96, "hi", "96%"), ("25 trees", 100, "ok", "100%"), ("100 trees", 99, "ok", "99%")], w=320, top=100, title="right on 54 bottles that were put aside"), "after a few dozen, nothing much happens"),
        step("The exam for free", "It examines itself",
             """The forest can also examine itself. Each bottle was left out by about a third of the trees, and only those may judge it. This free exam says ninety-six percent. On the bottles that we had put aside, it is one hundred. So is it perfect? No! There were only fifty-four bottles in that exam. If one more is wrong, that is two percent less. The free exam used all the others, more than twice as many. A small exam is a rough measure, so do not celebrate too
             early.""", bars([("the free exam", 96, "cold", "96%"), ("54 new bottles", 100, "ok", "100%")], w=320, top=100), "a small exam is only a rough measure"),
        step("What tells the growers apart", "Which measurements matter?",
             """Every measurement costs money. Which ones does the merchant really need? We ask with the same trick as before. We mix up one column, on bottles that the forest has not learned from, and watch how much worse it gets. The strength of the colour comes first, with twelve points. Then a substance called proline, with nine. After that, it quickly becomes little. Why so little for the others? Because several of them say something similar. If one is spoiled, another steps in. So a small number does not always mean that a column is
             useless.""", bars([("colour", 12.0, "ok", "12.0"), ("proline", 9.4, "ok", "9.4"), ("dilution", 3.3, None, "3.3"), ("flavanoids", 3.3, None, "3.3")], w=330, title="points worse when mixed up"), "two measurements do most of the work"),
        step("Two columns of pure chance", "Can we fool it?",
             """Now we play a prank. We add two columns that are pure chance: a random number for each bottle, and a coin toss. Does the forest fall for it? The library also has a quick list of what matters, made while the trees were growing. In that list, the random number gets half a percent. That is not much, but it is not nothing. If we mix up the two columns on new bottles, the loss is exactly zero. Remember this trick. If one of your real columns does not matter more than pure chance, you can leave it
             out.""", bars([("quick list: random number", .5, "bad", "0.5%"), ("quick list: coin toss", .1, "bad", "0.1%"), ("mixed up: both", 0, "ok", "0.0")], w=260), "pure chance does not help on new bottles"),
        step("One tree and a forest", "What to remember",
             """To sum up. A forest from the library is one of the best first tries for any table. You need hardly any settings: a hundred trees, and that is all. It is made of chance, and yet its result is steady. It examines itself with the examples that each tree has not seen. To find out what matters, mix up one column after the other on new examples. And if you want to know whether a column is worth anything, let it compete with pure
             chance.""", flow(("a table", "cold"), ("100 trees", "hi"), ("a steady vote", "ok"), box_w=170), "the best first try for a table"),
    ]
