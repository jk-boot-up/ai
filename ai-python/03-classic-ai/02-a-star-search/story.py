"""The story of a navigation system that has a feeling for the direction."""

from course import bars, flow, step
from demo import PLACES, ROADS

TITLE = "A-Star Search"
SUBTITLE = "The shortest drive between two towns. A good guess of the rest of the way saves most of the search."
ABOUT = """
A navigation system cannot look at every road of a country. A* (say "A star") adds one small thing to the search: a guess of how far it still is. Going on from the town where "driven so far" plus "guessed rest" is
smallest pulls the search towards the goal.

As long as the guess is never too high, the way that is found is still the shortest one. The straight line is such a guess, because no road is shorter than the crow flies.
"""
WORDS = [("cost so far", "the kilometres from the start to this town"), ("heuristic", "the guess of the rest of the way"), ("admissible", "a guess that is never too high"), ("Dijkstra's method", "the same search with a guess of zero: the nearest town first"),
         ("priority queue", "a waiting line where the smallest number is served first, not the oldest")]
CODE = ["shortest", "straight"]
CASES = [("Time, for n towns and m roads", "a perfect guess: only the towns on the way", "far fewer than all towns", "O(m log n): a guess of zero"), ("Space", "O(way)", "O(n)", "O(n)"), ("Length of the way", "a guess that is never too high: the shortest", "a guess a little too high: nearly the shortest", "a wild guess: a bad way")]
MISTAKES = [("A guess that is sometimes too high", "Then the best way can be missed. Straight lines are safe."), ("Stopping when the goal is seen for the first time", "Stop when it is taken out of the waiting line. Until then, a shorter way may turn up."), ("Mixing kilometres and minutes", "The guess and the roads need the same unit. For minutes, divide by the highest speed.")]
USE = ["Navigation, figures in computer games, robots that move", "Any search with a goal and an honest guess of the rest"]
AVOID = ["Ways from one town to all others: use Dijkstra's method", "No idea of the rest of the way: the guess is zero then, and nothing is saved"]
EXERCISES = [("You want the fastest drive, not the shortest. What do you change?", "Roads get minutes, and the guess is the straight line divided by the highest allowed speed."), ("What happens with a guess that is always exactly right?", "The search goes straight to the goal and looks at nothing else."),
             ("Which guess suits a town with streets like a chessboard?", "Blocks to the east plus blocks to the north. It is never too high, and better than the straight line.")]
SOURCES = ["Dijkstra, *A Note on Two Problems in Connexion with Graphs*, 1959.", "Hart, Nilsson and Raphael, *A Formal Basis for the Heuristic Determination of Minimum Cost Paths*, 1968.", "The towns are made up."]
HERO = 3


def roadmap(looked=(), way=(), extra=()):
    done, segments = set(), []
    on_way = {frozenset(p) for p in zip(way, way[1:], strict=False)}
    for a, near in ROADS.items():
        for b in near:
            if frozenset((a, b)) not in done:
                done.add(frozenset((a, b)))
                segments.append((*PLACES[a], *PLACES[b], "ok" if frozenset((a, b)) in on_way else "muted"))
    return dict(type="chart", x=(-2, 88), y=(0, 44), w=600, h=330, segments=segments + list(extra), points=[(*p, "ok" if t in way else "hi" if t in looked else None, t) for t, p in PLACES.items()], r=6, xticks=[], yticks=[])


def steps():
    crow = [(*PLACES[t], *PLACES["Elm"], "cold", "dash") for t in ("Birch", "Hazel")]
    way = ["Ash", "Birch", "Cedar", "Elm"]
    return [
        step("From Ash to Elm", "From Ash to Elm",
             """You sit in a car in the small town of Ash, and you want to drive to Elm. Elm lies in the east. There are ten towns on the map, and from Ash there are four roads: to Birch, to Fir, to Hazel and to Juniper. The roads have different lengths. So the way with the fewest towns is not always the shortest one. We need a search that counts kilometres, not steps. How does a navigation system do that?""",
             roadmap(["Ash", "Elm"]), "ten towns, and roads of different lengths"),
        step("The nearest town first", "The nearest town first",
             """The first idea is this. Always go on from the town that is nearest to the start. The nearest one is Hazel, with seventeen kilometres, then Birch and Juniper with nineteen, then Fir with twenty. This is the method of Dijkstra, and it is honest: when it reaches Elm, the way is certainly the shortest, fifty-nine kilometres. But listen to what it does on the way. Hazel lies in the west. Juniper lies in the west too. Elm lies in the east! It
             looks at all ten towns, also at those that lie in the wrong direction. A person would never do that.""", roadmap(PLACES, way), "the right way, but every town was looked at"),
        step("A guess of the rest", "How far is it still?",
             """What does a person do? A person has a feeling for the direction. So we add a guess: how far is it from here to Elm, as the crow flies? For each town, we add two numbers: the kilometres that we have driven, and the guess of the rest. For Birch, that is nineteen plus thirty-five, so fifty-four. For Hazel, it is seventeen plus sixty-two, so seventy-nine. Hazel is a little nearer to the start, but it lies on the wrong side. Now we always go on from the town with
             the smallest sum. That is Birch.""", roadmap(["Birch", "Hazel"], ["Ash"], crow), "driven so far, plus the crow's flight"),
        step("Towards the goal", "Straight towards the goal",
             """With the guess, the search runs towards the goal as if something pulled it there. From Ash to Birch, from Birch to Cedar, from Cedar to Elm. It finds the same way, with the same fifty-nine kilometres. But it looked at only four towns, not ten. The towns in the west were never touched. This search is called A star. It is just the nearest town first, with one small addition: the guess of the rest.""", roadmap([], way), "only four towns were looked at"),
        step("A guess that is too high", "When the guess lies",
             """Can we guess whatever we like? No. Let somebody spread a rumour: near Birch there are terrible road works, it takes ninety kilometres from there. That is not true, but our search believes it. It avoids Birch, drives through Fir and Gorse, and arrives after seventy-one kilometres. That is twelve more than needed. So there is one rule: the guess must never be too high. If it is too low, we only search a little more. The crow's flight is safe,
             because no road is shorter than a straight line.""", roadmap(["Birch"], ["Ash", "Fir", "Gorse", "Elm"]), "a guess that was too high: 71 km"),
        step("A large map", "On a large map",
             """With ten towns, it hardly matters. So take a town with three thousand six hundred crossings, with streets like a chessboard, and a goal twenty-five blocks away. Without a guess, the search spreads in all directions, and looks at almost thirteen hundred crossings. With the guess, it looks at twenty-six: just the ones on the way. This is why your telephone finds a way through a whole country in a moment. And figures in computer games walk around walls
             in the same way.""", bars([("without a guess", 1293, "bad", "1,293"), ("with a guess", 26, "ok", "26")], w=320), "crossings that were looked at"),
        step("A guess of the rest", "What to remember",
             """To sum up. When steps have different lengths, go on from the town with the shortest drive so far, not from the oldest one. That finds the shortest way, but it searches in all directions. Add a guess of how far it still is, and the search is pulled towards the goal. The guess must never be too high, or you may miss the best way. The better the guess, the less you have to search. A little knowledge about the problem saves
             a lot of work, and that is true for all of AI.""", flow("driven so far", ("plus the guess", "hi"), ("smallest sum first", "ok")), "a little knowledge saves a lot of searching"),
    ]
