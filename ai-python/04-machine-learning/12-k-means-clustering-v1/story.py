"""The story of a baker and three stalls."""

from course import flow, step
from demo import UNLUCKY, town
from kmeans import history

TITLE = "k-means Clustering"
SUBTITLE = "Where should a baker put three stalls in a town? Send everybody to the nearest one, move the stalls, and repeat."
ABOUT = """
Until now, every example came with the right answer. Here there is none. Nobody has written down which house belongs to which group. The computer finds the groups by itself, and that is called unsupervised learning.

k-means does it with two simple moves, over and over: everybody goes to the nearest centre, and each centre goes to the middle of its people.
"""
WORDS = [("unsupervised learning", "learning from examples without right answers"), ("cluster", "a group of points that lie close together"), ("centre, or centroid", "the middle of a group"), ("k", "how many groups there should be; we choose it"), ("k-means++", "a clever start: each further centre most likely far away from the others"), ("elbow", "the place in the curve where more groups stop helping much")]
CODE = ["nearest", "middles", "history", "spread_start", "kmeans"]
CASES = [("Time, n points, k centres, r rounds", "O(n · k): a lucky start", "O(n · k · r) with a few dozen rounds", "the number of rounds can explode, but that hardly ever happens"), ("Space", "O(n + k)", "O(n · k) here", "O(n · k) here"), ("Quality", "round groups of similar size", "good, after several tries", "an unlucky start, or groups that are long and bent")]
MISTAKES = [("Only one try", "Start several times, and take the smallest total"), ("Choosing the number of groups with the smallest total", "The total always gets smaller. Look for the bend."), ("Columns with different units", "Bring all to one range first"), ("Believing that the groups must exist", "k-means always finds as many as you ask for, even in pure chance")]
USE = ["Round groups, and an idea of how many there may be", "Placing things in the middle of people"]
AVOID = ["Long, bent or very different groups", "Many points far outside: they pull the centres away"]
EXERCISES = [("Why can the total never grow?", "Going to the nearest centre makes no way longer, and the middle is the place with the smallest sum of squared ways."), ("What happens with as many stalls as houses?", "The total is zero, and it is useless."), ("One house lies 100 kilometres outside. What happens?", "It pulls a stall far away, or gets one for itself.")]
SOURCES = ["Lloyd, 1957, published in 1982; Arthur and Vassilvitskii, *k-means++*, 2007.", "The town is made up."]
HERO = 4
X = town()
MARKS = ["cold", "hi", "bad"]


def town_map(centres=None, group=None, ways=False, extra=()):
    pts = [(float(p[0]), float(p[1]), MARKS[group[i]] if group is not None else None) for i, p in enumerate(X)]
    labels = [] if centres is None else [(float(c[0]), float(c[1]), "★", "new") for c in centres]
    seg = [(float(p[0]), float(p[1]), float(centres[g][0]), float(centres[g][1]), MARKS[g]) for p, g in zip(X, group, strict=True)] if ways else []
    return dict(type="chart", x=(0, 10), y=(0, 10), xticks=[], yticks=[], r=4, points=[*pts, *extra], labels=labels, segments=seg)


def steps():
    rounds = history(X, X[[0, 1, 2]])
    luck = history(X, UNLUCKY)[-1]
    return [
        step("Sixty houses, three stalls", "Three stalls for a town",
             """A baker wants to put up three stalls in a small town. There are sixty houses, and nobody should have to walk far. Where do the stalls go? If you look at the map, you see it at once: there are three quarters, and each should get a stall. But how does the computer see it? This time, nobody can tell it the right answer. No house has a sign that says, I belong to this quarter. There are only the places. Learning without right answers is called unsupervised learning.""",
             town_map(), "sixty houses, and no labels"),
        step("Round by round", "Everybody goes to the nearest stall",
             """The baker simply begins somewhere. He puts all three stalls in front of three houses in the south-west, right next to each other. That is a silly start, but it does not matter. Now comes the first move. Everybody goes to the nearest stall. So each stall gets its own customers. Twenty-seven houses belong to one, eight to another, and twenty-five to the third. Many people have to walk through the whole town. If we square all the ways and add them up, we get one thousand and
             sixty-three.""", town_map(*rounds[0]), "the stalls are close together, and the ways are long"),
        step("Round by round", "Each stall goes to its people",
             """Now the second move. Each stall goes to the middle of its own customers. That is just the average of their places. And then the first move again: everybody looks which stall is nearest now. For some people, it is a different one than before. After this single round, the total has fallen from one thousand and sixty-three to one hundred and thirty-three. The stalls have wandered apart, as if they had noticed that they were in each other's way. But nobody has told them
             to!""", town_map(*rounds[1]), "after one round"),
        step("Round by round", "Until nobody moves",
             """We repeat these two moves. People go to the nearest stall, and stalls go to the middle of their people. After the next round, the total is only fifty-four. Then nothing changes any more, and we are done. Each stall stands in the middle of a quarter with twenty houses. The computer has discovered the three quarters by itself. This method is called k-means. The k stands for the number of groups, and the mean is the average, to which each stall
             moves.""", town_map(*rounds[-1], ways=True), "three quarters, found without any help"),
        step("An unlucky start", "Bad luck",
             """Does this always work? Unfortunately not. Suppose that two stalls begin in the eastern quarter. They share it between them, and the third one has to serve both of the others. It stands in the middle of nowhere. No stall wants to move, because each one is already in the middle of its people. The total stays at four hundred and thirteen, eight times too much. What helps? Try it several times with different starts, and take the best. And choose the starting places so that they are far away from each
             other.""", town_map(*luck, ways=True), "nobody moves any more, and still it is bad"),
        step("How many stalls", "How many stalls?",
             """How did we know that there should be three? We try it out. With one stall, the total is seven hundred and eight. With two, it is three hundred and fifty-seven, and with three, only fifty-four. With four, five or six, it gets a bit smaller, but not by much. Of course: with a stall for each house, nobody would have to walk at all! So do not look for the smallest number. Look for the bend, where it suddenly stops falling steeply. It looks like an elbow, and it is at
             three.""", dict(type="chart", x=(0.5, 6.5), y=(0, 750), xlabel="stalls", ylabel="total", xticks=[(i, str(i)) for i in range(1, 7)], r=6, lines=[([(1, 708), (2, 357), (3, 54), (4, 46), (5, 40), (6, 34)], "cold")], points=[(1, 708, "cold"), (2, 357, "cold"), (3, 54, "ok"), (4, 46, "cold"), (5, 40, "cold"), (6, 34, "cold")]), "the bend is at three"),
        step("A new house", "What to remember",
             """To sum up. k-means finds groups without anybody knowing the right answers. It repeats two moves: everybody goes to the nearest centre, and each centre goes to the middle of its people. When nobody moves any more, it is done. Because it can get stuck, start several times and keep the best. You choose the number of groups, and the bend in the curve helps you. A new house simply goes to the nearest stall. And remember that the method always finds groups, even where there are
             none.""", flow(("to the nearest centre", "cold"), ("into the middle", "hi"), back="until nobody moves", box_w=190), "two moves, again and again"),
    ]
