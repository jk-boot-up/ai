"""The story of four ways to group, and three landscapes."""

import numpy as np
from course import bars, flow, step
from islands import SHAPES, ways

TITLE = "Clustering by Crowds and Family Trees with scikit-learn"
SUBTITLE = "Four ways to find villages compete in three landscapes. Which one wins? It depends on the land."
ABOUT = """
There is no best method for grouping. This project lets four of them compete on landscapes where we know the truth: rings, dense and thin villages, and round clouds that touch.

Each way has its own idea of what a group is. If you know these ideas, you know in advance who will win.
"""
WORDS = [("HDBSCAN", "tries out all reaches at once and keeps the groups that last longest"), ("Ward's rule", "join the two groups for which the spread grows least"), ("single linkage", "join by the nearest points"), ("complete linkage", "join by the farthest points"), ("adjusted Rand index", "how well two groupings agree: 1 is perfect, 0 is chance")]
CODE = ["rings", "dense_and_thin", "ways", "agreement"]
CASES = [("Time, k-means, n points", "O(n)", "O(n · rounds)", "O(n · rounds)"), ("Time, DBSCAN and HDBSCAN", "O(n log n)", "O(n log n)", "O(n²)"), ("Time, family tree", "O(n²)", "O(n²)", "O(n²)"), ("Space", "O(n)", "O(n)", "O(n²) for the family tree")]
MISTAKES = [("Looking for the best method", "Ask what a group should be: round, connected, or dense"), ("Comparing names of groups", "Group A of one method may be group B of another. The adjusted Rand index does not care."), ("Reading such a mark without knowing the truth", "In real life there is no truth to compare with. Then look at members, and use the silhouette.")]
USE = ["HDBSCAN as a first try on a map with noise", "k-means for round groups, and for very many points"]
AVOID = ["The family tree with more than some ten thousand points: it needs all distances"]
EXERCISES = [("Why does k-means get 0 for the rings?", "Both rings have the same middle. It cuts them in half like a cake."), ("Why does joining by the nearest points find the rings?", "Within a ring, there is always a neighbour close by, and between the rings there is a gap."), ("When does this rule fail?", "When a few points form a bridge between two groups.")]
SOURCES = ["Campello, Moulavi and Sander, *HDBSCAN*, 2013.", "The landscapes are made up."]
HERO = 0


def land(name, found=None):
    X, truth = SHAPES[name](450, np.random.default_rng(0))
    group = truth if found is None else found(X)
    group = group - min(0, group.min()) if found is None else group
    marks = {-1: "dim", 0: "cold", 1: "hi", 2: "ok", 3: "bad"}
    lo, hi = X.min(axis=0) - .3, X.max(axis=0) + .3
    return dict(type="chart", x=(float(lo[0]), float(hi[0])), y=(float(lo[1]), float(hi[1])), xticks=[], yticks=[], r=3, w=330, h=250, points=[(float(a), float(b), marks.get(int(g), "new")) for (a, b), g in zip(X, group, strict=True)])


def marks(shape, values):
    return bars([(n, max(v, 0), "ok" if v > .9 else "bad" if v < .7 else "hi", f"{v:.2f}") for n, v in zip(("k-means", "family tree", "DBSCAN", "HDBSCAN"), values, strict=True)], w=300, top=1, title=shape)


def steps():
    rings = SHAPES["a ring in a ring"](450, np.random.default_rng(0))[0]
    cake = ways(2)["k-means"]
    assert len(rings) == 450
    return [
        step("Three landscapes, four ways", "A competition",
             """There are many ways to find groups, and everybody says that theirs is the best. So we hold a competition. Four methods take part. k-means, which looks for middles. The family tree, which joins the nearest groups. Then the one that follows crowds, with a fixed reach. And its younger sister, which looks for the right reach by itself. They have to explore three landscapes. We have made these ourselves, so we know the truth. For each, there is a mark. One means perfect, and zero is as good as pure
             chance.""", flow(("a landscape", "cold"), ("four methods", "hi"), ("compare with the truth", "ok"), box_w=190), "four methods, three landscapes"),
        step("Three landscapes, four ways", "A ring in a ring",
             """The first landscape is a village in the shape of a ring, with a second ring around it. k-means gets a zero, which is as bad as guessing. Both rings have the same middle, so it does not know what to do, and cuts everything in half like a cake. The two methods that follow crowds are perfect. They simply walk along the ring from house to house. Between the rings, there is a gap that is too wide for them.""",
             land("a ring in a ring", cake), "k-means cuts the rings like a cake"),
        step("The rule for joining", "The rule for joining",
             """What about the family tree? It only got zero point one six. But wait! The question is how it measures the way between two groups. The usual rule keeps the groups small and round, and that is no use here. If we measure from the nearest house to the nearest house, the same method gets a one. Then it also goes round the ring, step by step. If we measure between the farthest houses, it fails again. So a small change in the rule decides about everything. When you read that a method is bad, ask how it was
             set.""", bars([("nearest points", 1.0, "ok", "1.00"), ("farthest points", .13, "bad", "0.13"), ("smallest spread", .16, "bad", "0.16")], w=300, top=1), "one method, three rules"),
        step("One reach does not fit all", "Dense and thin",
             """In the second landscape, there are two tiny, crowded villages, and one large, thin one, where the houses stand far apart. Now the fixed reach gets into trouble. If you look only a short way, a third of the people in the thin village seem to be alone, and it even falls into two parts. If you look further, the two crowded ones melt into one. There is no reach that fits all. The younger sister tries out all of them, and keeps the groups that hold together for a long time. With her, only four percent stay
             alone.""", bars([("fixed reach", 32, "bad", "32%"), ("finds it by itself", 4, "ok", "4%")], w=310, title="alone in the thin village"), "no single reach fits every village"),
        step("Three landscapes, four ways", "Clouds that touch",
             """The third landscape has three round clouds that touch each other a little. And here the winner is good old k-means, with zero point nine three. Those who follow crowds have a hard time. Between the clouds there is no gap, so they walk across, or they declare the houses at the edge to be lonely. So the method that failed completely with the rings is the best one here. And it is by far the fastest, too.""",
             marks("round clouds", (.93, .92, .76, .67)), "round clouds are made for k-means"),
        step("Three landscapes, four ways", "Who has won?",
             """So who has won? Nobody. Or everybody, once. Each method has its own idea of what a group is. For k-means, it is a round crowd around a middle. For those who follow crowds, it is everything that hangs together. For the family tree, it depends on the rule for joining. If you know what a group means in your task, you know who will win. If you do not know, try several. When different methods find the same groups, they are probably
             real.""", dict(type="grid", rows=[["0.00", "0.16", "1.00", "1.00"], ["0.97", "0.99", "0.87", "0.97"], ["0.93", "0.92", "0.76", "0.67"]], row_labels=["rings", "dense, thin", "round clouds"], col_labels=["k-means", "tree", "fixed reach", "any reach"], cell_w=92, marks={"0,0": "bad", "0,1": "bad", "0,2": "ok", "0,3": "ok", "1,0": "ok", "1,1": "ok", "1,2": "hi", "1,3": "ok", "2,0": "ok", "2,1": "ok", "2,2": "hi", "2,3": "bad"}), "nobody wins everywhere"),
        step("Three landscapes, four ways", "What to remember",
             """To sum up. There is no best way to group things, there are only different ideas of what a group is. If the groups are round, take k-means. If they are long and bent, or if there are lonely points, follow the crowd. If some are dense and others thin, take the one that finds its reach by itself. If you want to see who is related to whom, build a family tree, and think about the rule for joining. And do not trust a grouping that only one method has
             found.""", flow(("what is a group?", "hi"), ("choose the method", "cold"), ("try another one", "ok"), box_w=180), "first the question, then the method"),
    ]
