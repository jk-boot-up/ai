"""The story of lights at night and a family tree of cities."""

from course import bars, step
from demo import CITIES, lights
from islands import dbscan

TITLE = "Clustering by Crowds and Family Trees"
SUBTITLE = "Look down on a lake at night. Each chain of lights is a village, and a lonely light is just a farm."
ABOUT = """
k-means loves round groups, wants to know their number, and puts even the loneliest point into one of them. Real groups can be long and bent, and some points belong to nobody.

DBSCAN follows the crowd: from light to light, as long as enough of them are near. A family tree joins the two nearest groups again and again, and you cut it wherever it suits you.
"""
WORDS = [("DBSCAN", "a method that follows places with many points"), ("reach, or eps", "how far one looks around"), ("core point", "a point with enough others within its reach"), ("noise", "points that belong to no group"), ("hierarchical clustering", "joining the nearest groups, step by step"), ("dendrogram", "the drawing of such a family tree")]
CODE = ["dbscan", "family_tree", "cut"]
CASES = [("Time, crowds, n points", "O(n log n) with a tree for the map", "O(n log n)", "O(n²), as in the simple code here"), ("Time, family tree", "O(n²)", "O(n²)", "O(n³), as in the simple code here"), ("Space", "O(n)", "O(n) crowds, O(n²) tree", "O(n²)"), ("Quality", "groups with clear gaps", "one good reach for all", "one dense and one thin group: no reach fits both")]
MISTAKES = [("Guessing the reach", "Measure how far away the fourth nearest neighbour usually is"), ("Forcing lonely points into a group", "Being alone is an answer, too. Often these are the interesting ones."), ("Joining by the nearest points when a thin bridge lies between two groups", "Then both become one. Another rule for joining helps.")]
USE = ["Places on a map, and groups of any shape", "When it must be allowed to belong to nobody"]
AVOID = ["Groups that are very differently dense", "Very many columns: there, nothing is near"]
EXERCISES = [("On a line there are lights at 0, 1, 2, 10, 11, 12 and 30. Reach 1, a crowd is 3. What comes out?", "Two groups, and the light at 30 is alone."), ("At which height must you cut so that all cities but Lugano belong together?", "Between 79 and 126 kilometres."), ("What happens with an endless reach?", "Everything becomes one group.")]
SOURCES = ["Ester, Kriegel, Sander and Xu, *DBSCAN*, 1996.", "The lights are made up; the places of the Swiss cities are rounded."]
HERO = 1
X = lights()
MARKS = {-1: "bad", 0: "hi", 1: "cold"}


def night(group=None):
    pts = [(float(p[0]), float(p[1]), MARKS.get(int(g), "ok")) if group is not None else (float(p[0]), float(p[1]), None) for p, g in zip(X, group if group is not None else X, strict=True)]
    return dict(type="chart", x=(-5, 5), y=(-2, 6), xticks=[], yticks=[], r=4, points=pts)


def cities(joined, marks=None):
    names = list(CITIES)
    where = dict(zip(names, CITIES.values(), strict=True))
    return dict(type="chart", x=(5.8, 9.4), y=(45.7, 47.9), xticks=[], yticks=[], r=6, points=[(*where[n], (marks or {}).get(n), n) for n in names], segments=[(*where[a], *where[b], "ok") for a, b in joined])


def steps():
    found = dbscan(X, .7, 4)
    return [
        step("Lights at night", "Lights at night",
             """You stand on a mountain at night, and look down on a lake. Below you are one hundred and forty-five lights. You notice at once that there is a long village that follows the shore, like a bow. Inside the bow, there is a second one, round, at the harbour. And a few lonely lights are farms. How did you see that? Not by a middle point. The middle of the long village lies in the water, where nobody lives! So k-means would get into trouble here. You have done something else. Your eye wandered from light to
             light.""", night(), "a bow, a round village, and some farms"),
        step("Follow the crowd", "Follow the crowd",
             """That is how we do it now. Take any light, and look around it, as far as you can throw a stone. Are there enough other lights? If there are at least four, counting your own, you are in a village. Then go to each of these neighbours, and do the same there. So you wander from light to light, and all the lights that you reach belong to the same village. When it does not go any further, the village is complete. Then you look for the next light that has not been visited. This finds the bow with ninety lights, and the harbour with
             fifty.""", night(found), "two villages, and five that stay alone"),
        step("Follow the crowd", "It is all right to be alone",
             """And the farms? If you stand at a farm and look around, there is nobody. A farm is no crowd, and no crowd is near. So it stays alone, and that is a fine answer. Five lights belong to nobody. This is a great advantage of the method. k-means would have forced each farm into one of the villages, and the farm would have pulled the middle towards it. And we did not have to say how many villages there are, either. Often the lonely ones are even the most interesting: a strange payment, or a broken
             sensor.""", bars([("at the shore", 90, "hi", "90"), ("at the harbour", 50, "cold", "50"), ("alone", 5, "bad", "5")], w=330), "nobody told it how many villages there are"),
        step("Too short, too far", "How far do you look?",
             """But one thing has to be chosen: how far you look around. If you look only one step, you hardly find any neighbours. Then the village breaks into nine pieces, and more than half of all the lights think that they are alone. If you look very far, across the bay, both villages and all the farms become one. In between lies the right reach. A good hint is to measure how far away the fourth nearest neighbour is for most lights. Look a bit further than
             that.""", bars([("too short", 9, "bad", "9 groups, 76 alone"), ("just right", 2, "ok", "2 groups, 5 alone"), ("too far", 1, "bad", "1 group, nobody alone")], w=280), "the reach decides"),
        step("A family tree of cities", "A family tree of cities",
             """There is another way that needs no reach at all. We take seven Swiss cities. In the beginning, each is a group of its own. Then we join the two that are nearest: Zurich and Lucerne, forty kilometres. Then the next nearest: Geneva and Lausanne, with fifty-two. Then Bern joins Zurich and Lucerne. So the groups grow, until all of them are together. Lugano comes last, because it lies on the other side of the Alps. In the end, we have a family tree, and it tells us who is closely related to whom.""",
             cities([("Zurich", "Lucerne"), ("Geneva", "Lausanne"), ("Bern", "Lucerne"), ("Basel", "Bern")], {"Zurich": "hi", "Lucerne": "hi", "Bern": "hi", "Basel": "hi", "Geneva": "cold", "Lausanne": "cold", "Lugano": "bad"}), "always join the two nearest groups"),
        step("Cut the tree", "Cut it where you like",
             """How many groups are there now? You decide, by cutting the tree at some height. If you allow only ways up to fifty kilometres, almost every city stays alone. At seventy, there are three groups: the north, the west at Lake Geneva, and Lugano. At one hundred, only Lugano is still by itself. The tree does not have to be calculated again for that. It holds all the answers at once, from everybody alone to everybody
             together.""", bars([("cut at 50 km", 6, None, "6 groups"), ("cut at 70 km", 3, "ok", "3 groups"), ("cut at 100 km", 2, None, "2 groups")], w=310), "one tree, many answers"),
        step("Follow the crowd", "What to remember",
             """To sum up. Groups do not have to be round. If you follow the crowd from neighbour to neighbour, you find villages of any shape. You do not have to say how many there are, and whoever has no neighbours may stay alone. You only choose how far to look. A family tree joins the two nearest groups again and again, and you cut it at the height that suits you. So first ask what a group means for you. Being near to a middle, or being connected with each
             other?""", night(found), "a group is a chain of neighbours"),
    ]
