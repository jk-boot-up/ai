"""The story of a used car and a crowd of advisers."""

from course import bars, flow, step

TITLE = "Random Forest"
SUBTITLE = "Should you buy this used car? One adviser is nervous. A hundred who have seen different cars are wise."
ABOUT = """
A single decision tree changes its mind with every few new examples. A forest turns this weakness into a strength: it grows many trees, makes sure that they differ, and lets them vote.

The trick is the word "differ". A hundred advisers who have all read the same newspaper are worth no more than one. So every tree sees other cars, and at every question only a few of the columns.
"""
WORDS = [("ensemble", "many models that decide together"), ("bootstrap sample", "as many examples as there are, drawn with putting back, so that some come twice and others not at all"), ("bagging", "one model for each such sample, and then a vote"), ("out-of-bag", "the examples that a tree has not seen: an exam for free"), ("feature importance", "how much worse it gets when one column is mixed up")]
CODE = ["Forest", "Tree"]
CASES = [("Time to learn, t trees, n rows", "O(t · n log n)", "O(t · n log² n)", "O(t · n²)"), ("Time for one answer", "O(t)", "O(t · log n)", "O(t · n)"), ("Space", "O(t · n)", "O(t · n)", "O(t · n): the whole forest is kept"), ("Quality", "clearly better than one tree", "a little better", "useless columns everywhere: the few drawn ones say nothing")]
NOTE = "More trees never make a forest overfit. They only make it slower. After about a hundred, little changes."
MISTAKES = [("All trees see the same", "Draw the examples and the columns by chance"), ("Hoping that more trees repair bad columns", "A crowd of blind people does not see either"), ("Reading a vote of 28% as an exact chance", "It says how much the trees agree. That is a good hint, but not a measured chance.")]
USE = ["Tables of any kind, as a strong model that needs hardly any settings"]
AVOID = ["When the decision must be explained in one sentence: take one small tree", "When the answer may lie outside of everything seen: trees cannot continue a line"]
EXERCISES = [("Three advisers are right in 65% of the cases, independently. How often is the majority right?", "About 72%."), ("What if each adviser is right in only 40%?", "Then a larger crowd is even more often wrong. The crowd makes strong what is there."), ("Why does each tree see only about 63% of the cars?", "With 300 draws, the chance that a car is never drawn is about 37%.")]
SOURCES = ["Breiman, *Random Forests*, 2001.", "Condorcet, 1785, worked out how often a majority is right.", "The cars are made up."]
HERO = 2


def steps():
    return [
        step("The wisdom of a crowd", "Ask one, or ask many?",
             """You want to buy a used car, and you do not know much about cars. You could ask a friend. She is right in sixty-five of a hundred cases. That is better than a coin, but not good. Now ask eleven such friends, and do what most of them say. Then you are right in eighty-five of a hundred cases! With one hundred and one friends, you are practically always right. Not one of them has become any wiser. How can that be? Their mistakes lie in different places, and in the vote they cancel each other
             out.""", bars([("1 adviser", 65, None, "65%"), ("11 advisers", 85, "hi", "85%"), ("101 advisers", 100, "ok", "nearly 100%")], w=310, top=110), "the majority is right more often than its members"),
        step("Friends who have read the same newspaper", "The same newspaper",
             """But there is a catch, and it is a big one. The friends must think independently. If all of them have read the same newspaper, they make the same mistake, and a hundred of them are worth no more than one. Our advisers are decision trees. If we grow a hundred trees from the same cars, we get the same tree a hundred times. So we must make them different. For each tree, we draw three hundred cars from our three hundred, and after each draw we put the car back. Some come twice, and others never. So each tree sees about sixty-three
             percent of the cars.""", dict(type="grid", rows=[["A", "B", "B", "D", "E", "E"], ["A", "A", "C", "D", "F", "F"], ["B", "C", "C", "D", "E", "F"]], row_labels=["tree one sees", "another sees", "one more sees"], cell_w=56, marks={"0,1": "hi", "0,2": "hi", "0,4": "hi", "0,5": "hi", "1,0": "hi", "1,1": "hi", "1,4": "hi", "1,5": "hi", "2,1": "hi", "2,2": "hi"}), "cars drawn with putting back: some twice, some never"),
        step("Asking more and more trees", "A forest is better than its trees",
             """And there is one more trick. At each question, a tree may not choose from all columns. We draw two of the four by chance, and it has to take one of those. So even the best column is sometimes missing, and the trees become really different. Each single tree is even worse now, right in seventy-seven of a hundred cases on average. But together, a hundred of them reach eighty-three. The best single tree has only eighty-two, and nobody could have told us before which one that would be. This is a random
             forest.""", bars([("a single tree", 77, None, "77%"), ("5 trees", 81, None, "81%"), ("25 trees", 82, "hi", "82%"), ("100 trees", 83, "ok", "83%")], w=320, top=100), "weak alone, strong together"),
        step("One car", "Now to your car",
             """The car that you want is seven years old. It has done one hundred and forty thousand kilometres, had two owners, and shows some rust. We ask the hundred trees. Twenty-eight say buy, and seventy-two say leave it. So better keep looking. The vote tells you more than yes or no. It tells you how much the advisers agree. If it were fifty-one to forty-nine, you should have the car checked by a mechanic. With ninety-nine to one, you would not need to.""",
             bars([("buy", 28, "ok", "28 trees"), ("leave it", 72, "bad", "72 trees")], w=330, top=100), "most trees say: leave it"),
        step("An exam for free", "An exam for free",
             """A forest has a wonderful side effect. Each tree has never seen about a third of the cars. So we can ask it about exactly those. For every car, only the trees vote that do not know it. That is an honest exam, and we did not have to put any cars aside. Here the free exam says eighty-five percent. On a thousand really new cars, it is eighty-three. That is close enough. When you have only a few examples, this is worth a lot, because every single one can be used for
             learning.""", bars([("the free exam", 85, "cold", "85%"), ("really new cars", 83, "ok", "83%")], w=320, top=100), "judged by the trees that have not seen the car"),
        step("What matters", "What matters?",
             """You can read one tree, but nobody can read a hundred. So how do we find out what the forest looks at? We play a trick on it. We take the column with the rust, and shuffle it, so that every car gets the rust of some other car. Then we ask again. The forest gets fourteen points worse. So the rust mattered a lot. The same with the kilometres costs ten points, and so does the age. The number of owners costs only one point. This works with any model, no matter how complicated it is
             inside.""", bars([("rust", 13.9, "ok", "13.9"), ("kilometres", 10.3, "ok", "10.3"), ("age", 9.8, "ok", "9.8"), ("owners", 1.4, None, "1.4")], w=320, title="points worse when mixed up"), "spoil a column, and see what it costs"),
        step("Asking more and more trees", "What to remember",
             """To sum up. One tree is nervous, but many trees that differ are wise together. Each tree sees other examples, drawn with putting back. And each question may choose only from a few columns. Then all of them vote, and their mistakes cancel out. The examples that a tree has not seen give you an exam for free. You can no longer read a forest like a single tree, but you can spoil one column after the other, and see what matters. When you have a table and no time, begin with a
             forest.""", flow(("many samples", "cold"), ("many different trees", "hi"), ("one vote", "ok"), box_w=180), "different advisers, one vote"),
    ]
