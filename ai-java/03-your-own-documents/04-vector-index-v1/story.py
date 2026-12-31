"""The story of a hundred thousand photos, and of the drawers that make the search fast."""

from course import bars, flow, step

TITLE = "Vector Index"
SUBTITLE = "Among a hundred thousand photos, somebody looks for similar ones. With drawers, 1,668 comparisons are enough instead of a hundred thousand, and hardly anything is missed."
ABOUT = """
A search by meaning compares the question with every text. With a hundred thousand of them, this becomes slow, and with many millions, it is impossible.

An index sorts the places on the map into drawers, and opens only a few of them for each question. That is a deal: a lot of speed for a little accuracy. This project builds such an index in plain Java, and measures the deal exactly.
"""
WORDS = [("vector index", "a structure that finds near places without looking at all of them"), ("approximate search", "very fast, and it may miss a few"), ("cluster", "a cloud of places that lie close together, here a drawer"), ("k-means", "a method that finds such clouds by itself"), ("recall", "how many of the really best ones were found"), ("heap", "a structure that always has the smallest one at the front, here Java's PriorityQueue")]
CODE = ["Index.search", "Index.best", "Index.nearest"]
CASES = [("One search among n places, with k drawers and p of them open", "O(k + n p / k)", "O(k + n p / k), so about the square root of n if k is chosen well", "O(n), when everything lies in one drawer"), ("Building it, with r rounds", "O(n k r)", "O(n k r)", "O(n k r)"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The simple rival is to look at everything. Up to some ten thousand texts, that is fast enough in Java, always exact, and needs no building."
MISTAKES = [("An index for a thousand texts", "It only makes things more complicated. First measure whether you are too slow at all"), ("Speed without measuring what is missed", "Compare with the exact search for a sample of questions"), ("Sorting everything to find the best ten", "Keep only ten while you walk through. That is much less work"), ("Never building it again", "When many new texts arrive, the drawers no longer fit")]
USE = ["From some hundred thousand texts or pictures", "When a small loss does not matter"]
AVOID = ["When nothing at all may be missed, for example with legal documents"]
EXERCISES = [("With a thousand drawers, one search takes more comparisons than with three hundred. Why?", "All labels have to be compared as well. With a thousand drawers, that alone is a thousand comparisons."), ("How many drawers would you take for a million photos?", "Around a thousand, the square root. Then the labels and the content of a drawer take about the same effort."),
             ("Which photos are missed when only one drawer is open?", "Those near the border. Their neighbours lie in the drawer next to it.")]
SOURCES = ["The photos are invented places on a map with 32 numbers each, in 300 clouds of different density. Real maps have more numbers. All comparisons are counted."]
HERO = 2


def steps():
    return [
        step("Looking at everything", "A hundred thousand holidays",
             """You have a website with holiday photos, a hundred thousand of them. Each one has a place on a map of meanings. Beaches lie near beaches, and mountains near mountains. Somebody clicks on a picture, and wants to see ten similar ones. So your program compares it with all the others, a hundred thousand times. For one visitor, that still works. For a thousand visitors at the same time, or with a hundred million photos, it does not. Does somebody who is looking for a beach really have to look through all the mountains as well?""",
             flow(("one photo", "cold"), ("100,000 comparisons", "bad"), ("ten similar ones", "ok")), "the certain way, and the long way"),
        step("Drawers", "A cabinet with drawers",
             """At home, you would never do that. You would have a cabinet with drawers. Beaches here, mountains there. We build the same in Java. But who writes the labels? With so many photos, nobody wants to. So we let the computer find them. We begin with three hundred photos, picked at regular intervals, as labels. Every photo goes into the drawer whose label is nearest. Then each label is moved to the middle of its drawer. And again, sort, and move. After a few rounds, similar things lie together. In each drawer, there are about three hundred and thirty photos.""",
             flow(("sort into drawers", "cold"), ("move the labels", "hi"), ("fitting drawers", "ok"), back="a few rounds"), "the drawers find themselves"),
        step("Opening only some", "Open only a few",
             """Now the visitor comes with a photo. First, we read only the labels. Three hundred comparisons, that is quick. Then we open the best drawer, and look at what is in it. Altogether, that is six hundred and eighty-one comparisons instead of a hundred thousand! And how good is the result? We compare with the certain way. Of the ten best photos, ninety-three percent are found. A few are missing. They lie near the border, in the drawer next to it. So we open four drawers. Now it takes about seventeen hundred comparisons, and ninety-eight percent are there.""",
             dict(type="grid", rows=[["681", "93 percent"], ["1,668", "98 percent"], ["5,619", "99.9 percent"], ["100,000", "100 percent"]], row_labels=["1 open", "4 open", "16 open", "everything"], col_labels=["comparisons", "found"], marks={"0,0": "ok", "0,1": "hi", "1,0": "ok", "1,1": "ok", "2,0": "hi", "2,1": "ok", "3,0": "bad", "3,1": "ok"}), "a lot of speed, for a tiny loss"),
        step("Opening only some", "A good deal?",
             """So this is a deal. You give away a little certainty, and get a lot of speed. With holiday photos, it is wonderful. If one of ten beaches is only the eleventh best, nobody will ever notice. With other things, it is different. If a lawyer is looking for the one contract that counts, or a doctor for a warning, then two percent are too many. The nice thing is that you do not have to decide for ever. The number of open drawers is a knob. You can turn it for each question, more towards fast, or more towards certain. If you open them all, it is exact again.""",
             bars([("1 open", 93, "hi", "93 percent"), ("4 open", 98, "ok", "98 percent"), ("16 open", 100, "ok", "99.9 percent")], w=280, title="of the best ten"), "a knob between fast and certain"),
        step("How many drawers?", "How many drawers?",
             """If drawers are so good, why not take a thousand of them? We try it. With only thirty, each drawer is overfull, and we need more than three thousand comparisons. With three hundred, it is six hundred and eighty-one. And with a thousand, it goes up again! Why? Because the labels have to be read as well. A thousand labels are a thousand comparisons, before you have even opened a drawer. A good rule of thumb is the square root of the number of photos. For a hundred thousand, that is a little more than three hundred.""",
             bars([("30 drawers", 3367, "bad", "3,367"), ("300 drawers", 681, "ok", "681"), ("1,000 drawers", 1138, "hi", "1,138")], w=270, title="comparisons, one open"), "not too few, and not too many"),
        step("Looking at everything", "The best ten, without sorting",
             """A small story from our workshop. The certain search was terribly slow at first, and we had to stop the program after a minute. It was not because of the comparing. We had sorted all hundred thousand results, only to take the first ten! That is like putting a whole crowd in order of height, to find the ten tallest. It is better to walk along once, and to keep only ten. If somebody comes who is taller than the smallest of them, they swap. Java has a structure for that, called a priority queue. Then it was suddenly fast.""",
             flow(("walk along once", "cold"), ("taller than the smallest?", "hi"), ("swap", "ok")), "keep ten, do not sort a hundred thousand"),
        step("Opening only some", "What to remember",
             """To sum up. Comparing a question with everything is exact, and too slow at some point. An index sorts the places on the map into drawers that it finds by itself. A search reads the labels, and opens only the nearest drawers. So a few comparisons do the work of a hundred thousand, and nearly everything is found. How many you open is up to you. Always measure what is missed, against the certain way. And as long as you have only a few thousand texts, leave it. The simplest search is then the best one.""",
             flow(("read the labels", "cold"), ("open a few drawers", "hi"), ("the best ten", "ok")), "look in the right place, not everywhere"),
    ]
