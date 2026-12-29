"""The story of a post office that reads digits by comparing them."""

from course import bars, flow, step
from fruit import digits

TITLE = "Nearest Neighbours with scikit-learn"
SUBTITLE = "A post office reads handwritten digits by looking for the most similar old ones. And a tree finds them quickly."
ABOUT = """
From fruits to handwriting is a small step: a little picture of a digit is just a list of 64 numbers, and two pictures are alike if their lists are close.

With the library, this project chooses the number of neighbours by itself, reads digits almost without mistakes, finds neighbours without looking at all of them, and shows why the idea of "near" gets lost when there are too many numbers.
"""
WORDS = [("k-d tree", "a tree that cuts the map into boxes, so that most of them never have to be looked at"), ("grid search", "trying all combinations of settings, each with several exams"), ("pipeline", "preparing the data and the model, joined into one"), ("curse of dimensionality", "with very many numbers, everything is about equally far from everything")]
CODE = ["best_model", "distances_needed", "crowded"]
CASES = [("Time for one answer, n examples", "few columns, with a tree: O(log n)", "somewhere in between", "many columns: O(n), the tree does not help"), ("Time to learn", "O(n) without a tree", "O(n log n) with a tree", "O(n log n)"), ("Space", "O(n)", "O(n)", "O(n)")]
MISTAKES = [("Using a tree for hundreds of columns", "It has to look into nearly every box. Use brute force, or an index that is allowed to miss a little."), ("Scaling before the split", "Put the scaler into the pipeline"), ("Choosing k on the exam", "GridSearchCV holds its own exams inside the training data")]
USE = ["Small pictures, short lists of numbers, a few thousand examples"]
AVOID = ["Large photos: a digit that is moved by three points looks completely different to this method"]
EXERCISES = [("Why does a tree help so much on a map?", "The circle around the question touches only a few boxes."), ("What do 'weighted votes' change?", "Near neighbours count more than far ones, so more of them can be asked without harm."), ("The digit is moved a little to the right. What happens?", "Many points differ at once, and it looks far away. The project about convolution solves this.")]
SOURCES = ["The digits come with scikit-learn: a part of the *Optical Recognition of Handwritten Digits* data set by Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 0


def digit(i):
    X, _, y, _ = digits()
    rows = X[i].reshape(8, 8)
    return dict(type="heat", rows=[[int(v) for v in r] for r in rows], text=False, cell=30, title=f"a {y[i]}")


def steps():
    return [
        step("Handwritten digits", "Reading postcodes",
             """Imagine a post office. Thousands of letters arrive, and on each one, somebody has written a number by hand. Every person writes a six a little differently. Nobody could write down a rule for what a six looks like. But we have more than twelve hundred old digits for which we know the answer. For the computer, each one is a tiny picture with eight rows and eight columns. That makes sixty-four points, and each point is a number that says how dark it is. So a digit is a list of sixty-four numbers. And lists we can
             compare.""", digit(0), "64 numbers, from white to black"),
        step("How many neighbours", "Let the library choose",
             """A new digit arrives. We compare it with all old ones, point by point, and take the nearest. But how many should vote? We do not guess, we let the library find out. It tries one, three, five, nine and twenty-five neighbours, and it holds five exams for each. Five neighbours are best, with ninety-eight point four percent. With twenty-five it gets a little worse, because digits that only look a bit similar begin to join in. All of this happens inside the old digits. The new ones stay in the
             drawer.""", bars([("1 neighbour", 98.3, None, "98.3%"), ("3", 98.2, None, "98.2%"), ("5", 98.4, "ok", "98.4%"), ("9", 97.9, None, "97.9%"), ("25", 96.5, "bad", "96.5%")], w=320, top=110), "five neighbours are best"),
        step("The exam", "Ten mistakes in five hundred and forty",
             """Now the exam, with five hundred and forty digits that it has never seen. It gets ten of them wrong. That is ninety-eight percent, for a method that has learned nothing at all! And the mistakes are easy to understand. A two was taken for a one, a nine for a three, and an eight for a three. With only eight times eight points, people would hesitate too. Whenever you have a model, look at its mistakes. They tell you more than the percentage.""",
             bars([("right", 530, "ok", "530"), ("wrong", 10, "bad", "10")], w=330), "a two for a one, a nine for a three"),
        step("Finding neighbours without looking at all of them", "Do not look at everybody",
             """Comparing with every old digit takes time. Can it go faster? Think of a town map. If you look for the nearest bakery, you do not check bakeries on the other side of town. The library cuts the map into boxes, and then those into smaller boxes. When you ask for neighbours, it opens only the boxes nearby. With one thousand points on the map, it looks at about fifty of them. And with one hundred thousand points, it is still about fifty! The town has become a hundred times larger, and the work has stayed the
             same.""", bars([("1,000 points", 53, "ok", "53 looked at"), ("100,000 points", 50, "ok", "50 looked at")], w=300, top=100), "a hundred times more points, the same work"),
        step("When everything is far away", "When everybody is a stranger",
             """But there is a catch. On a map there are two numbers for each place, and near really means near. The nearest point is a hundred times closer than the farthest one. With a hundred numbers for each thing, the nearest is already two thirds as far away as the farthest. With a thousand, it is almost ninety percent. So all of them are about equally far, and the word neighbour loses its meaning. Imagine that you compare people by a thousand random facts. Then everybody is a stranger. That is why it matters so much which numbers you choose. Good ones make alike things
             near.""", bars([("2 numbers", 1, "ok", "1%"), ("10", 23, None, "23%"), ("100", 68, "hi", "68%"), ("1,000", 89, "bad", "89%")], w=330, top=100, title="the nearest, compared with the farthest"), "with too many numbers, nobody is near"),
        step("How many neighbours", "What to remember",
             """To sum up. A picture is a list of numbers, and alike pictures have lists that are close. So nearest neighbours can even read handwriting. Let the library choose how many neighbours to ask, with exams inside the old examples. On a map with few numbers, a tree of boxes finds the nearest ones without looking at all. With very many numbers, everything is about equally far, and near means nothing. So the most important question is not how you search, but by which numbers you compare. We will learn later how a
             network finds good ones.""", flow(("a picture", "cold"), ("64 numbers", "hi"), ("the 5 nearest vote", "ok"), box_w=170), "alike things have lists that are close"),
    ]
