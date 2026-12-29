"""The story of the tennis players with a thermometer."""

from course import bars, step

TITLE = "Decision Tree with scikit-learn"
SUBTITLE = "Not warm or cold, but 12.1 degrees: a tree that finds its own borders, and is cut back until it makes sense."
ABOUT = """
Real measurements are numbers and not words. So the tree has to find out by itself where warm begins: it tries every possible border and takes the best.

Then comes the gardener. A full tree with 115 leaves knows every old day by heart. Cut back to five leaves, it is right more often, and you can read it in ten seconds.
"""
WORDS = [("threshold", "the border between left and right, such as 12.1 degrees"), ("Gini impurity", "how mixed a group is: 0 if all are the same, one half if it is fifty to fifty"), ("cost-complexity pruning", "every leaf costs something, so that only useful ones stay"), ("feature importance", "how much each column has helped to clear up"), ("variance", "how much the model changes when the examples change")]
CODE = ["best_cut", "cut_back", "as_text"]
CASES = [("Time to grow, n rows and k columns", "O(k · n log n)", "O(k · n log n) for each level", "O(k · n²) if each cut takes off one row"), ("Time for one answer", "O(1)", "O(log n)", "O(n) for a very lopsided tree"), ("Space", "O(leaves)", "O(leaves)", "O(n)"), ("Quality", "cut back: 88% on new days", "full: 80%", "full, with only 60 days: 63%")]
MISTAKES = [("Leaving the tree to grow, because 100% looks so good", "Set `max_depth`, `min_samples_leaf` or `ccp_alpha`"), ("Reading the importance as a cause", "It says what this tree has used. A twin column can take the credit."), ("Scaling the columns first", "Not needed: a tree only asks whether something is above or below a border")]
USE = ["A decision that has to be explained", "Columns with different units and strange scales"]
AVOID = ["When a single tree is too nervous: take a forest"]
EXERCISES = [("The rule behind the data says 12 degrees, wind 25, and rain 1. What did the tree find?", "12.1 degrees, wind 24.6 and rain 1.1: very close."), ("Why is 90% the best possible mark here?", "One day in ten is a surprise that nothing explains."), ("Why does the tree ask about the temperature twice?", "It must be neither too cold nor too hot, and a single question can only cut at one place.")]
SOURCES = ["Breiman, Friedman, Olshen and Stone, *Classification and Regression Trees*, 1984.", "The days are made up."]
HERO = 3


def small(path=False):
    on = "new" if path else "hi"
    return dict(type="tree", nodes=[("r", "rain over 1.1?", on), ("x", "stay", "bad"), ("t", "over 12.1 degrees?", on), ("c", "stay", "bad"), ("w", "wind over 24.6?", on), ("y", "stay", "bad"), ("h", "over 30.9 degrees?", on), ("z", "stay", "bad"), ("p", "play", "ok")],
                edges=[("r", "x", "yes"), ("r", "t", "no"), ("t", "c", "no"), ("t", "w", "yes"), ("w", "y", "yes"), ("w", "h", "no"), ("h", "z", "yes"), ("h", "p", "no")])


def steps():
    return [
        step("Days as numbers", "From words to numbers",
             """The two tennis players have bought instruments. They no longer write down warm or cold, but twenty point eight degrees. The wind has a speed, and the rain is measured in millimetres. That is better, but now we have a new problem. With words, a question had three possible replies: sunny, cloudy, rainy. With numbers, there are endless possibilities. Nobody wants a tree with one branch for every tenth of a degree. So we ask in another way: is it warmer than, say, twelve degrees? Yes or no. But why
             twelve?""", dict(type="grid", rows=[["20.8", "9.0", "0.0", "played"], ["24.6", "42.7", "3.3", "stayed"], ["20.6", "19.2", "0.0", "played"]], col_labels=["degrees", "wind", "rain", ""], cell_w=88, marks={"0,3": "ok", "1,3": "bad", "2,3": "ok"}), "three of six hundred days"),
        step("Where to cut", "Try every border",
             """The computer simply tries them all. It sorts the days by temperature, and puts the border between the coldest and the next. How mixed are the two groups? Then it moves the border one day further, and looks again. After one walk through the list, it knows the best place. For the temperature that is twelve point one degrees, and for the wind twenty-four. For the rain it is one point one millimetres, and there the two groups are the least mixed. So the tree begins with the
             rain.""", bars([("temperature, at 12.1", .429, None, "0.429"), ("wind, at 24.2", .441, None, "0.441"), ("rain, at 1.1", .375, "ok", "0.375")], w=300, top=.6, title="how mixed the groups still are"), "the rain gives the clearest groups"),
        step("Full tree and cut tree", "Call the gardener",
             """We let the tree grow until every old day is right. It gets one hundred and fifteen leaves, and one hundred percent on old days. On new ones it gets eighty. Now we call the gardener. The rule is: every leaf costs something. A branch may only stay if it brings more than it costs. How high should the price be? The library tries out thirty prices with five exams each. What is left is a small tree with five leaves. On old days it is a little worse. But on new days it gets eighty-eight percent, and more than ninety is not
             possible.""", bars([("full, 115 leaves", 80, "bad", "80%"), ("cut back, 5 leaves", 88, "ok", "88%")], w=300, top=100, title="right on new days"), "smaller, and better"),
        step("Read the tree", "A tree that you can read",
             """Now we can read it aloud. Is there more than about one millimetre of rain? Then stay at home. Is it colder than twelve degrees? Stay at home. Is the wind faster than twenty-five? Stay at home. Is it hotter than thirty-one? Stay at home. Otherwise: play! It sounds as if one of the two friends had said it. And in fact these are almost exactly the rules by which the days were made up. The tree has found them out again, from nothing but
             examples.""", small(), "four questions, five leaves"),
        step("What mattered", "What mattered?",
             """The library can also tell us what helped the most: temperature thirty-nine percent, rain thirty-five, wind twenty-seven. So all three matter. But be careful with such numbers. They only say what this one tree has used. If we had measured the temperature twice, with two thermometers, they would have to share the credit, and each would look unimportant. It is the same trap as with the price list of the flats.""",
             bars([("temperature", 39, "ok", "39%"), ("rain", 35, None, "35%"), ("wind", 27, None, "27%")], w=320, top=60), "what this tree has used"),
        step("A nervous model", "A nervous model",
             """Now for the great weakness. We give the tree only sixty days, and repeat that with other sixty days, and with others again. Each time, it begins with the rain, but the rest looks different. One tree has twelve leaves, another eighteen. One is right in eighty-seven percent of the new days, another in only sixty-three. So the tree is nervous. A few other examples, and it changes its mind. With people like that, it helps to ask not one, but many, and to let them vote. And that is just what comes
             next.""", bars([("one tree", 77, None, "77%"), ("another", 63, "bad", "63%"), ("one with 80", 80, None, "80%"), ("one more", 87, "ok", "87%")], w=320, top=100, title="four trees, grown from different days"), "other days, another tree"),
        step("Read the tree", "What to remember",
             """To sum up. With numbers, a tree asks: is it above or below a border? It tries every border, and takes the one that leaves the groups least mixed. Left alone, it grows until it knows everything by heart. So cut it back: every leaf has to earn its place. The small tree is better on new days, and you can read it aloud. But a single tree is nervous, and changes with every new handful of examples. If you want to explain a decision, take one tree. If you want to be right, take a
             forest.""", small(), "stay, stay, stay, stay, otherwise play"),
    ]
