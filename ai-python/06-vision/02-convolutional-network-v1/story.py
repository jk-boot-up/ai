"""The story of digits that may stand anywhere on the sheet."""

from course import bars, flow, step
from network import moved_digits

TITLE = "Convolutional Network"
SUBTITLE = "A digit may stand anywhere on the sheet. One network gets confused, and another does not care."
ABOUT = """
An ordinary network can read digits, as long as they are always in the same place. If they move, it has to learn each of them again at every place.

A network with windows does not have this problem, because the same window looks everywhere. Here it is built by hand, layer by layer, with the blame on its way back.
"""
WORDS = [("convolutional network", "learned windows, then smaller, and a decision at the end"), ("feature", "something that a window has learned to find, such as an edge or a curve"), ("weight sharing", "the same weights are used at every place"), ("max pooling", "only the strongest answer of each small square goes on"), ("overfitting", "learning by heart")]
CODE = ["Windows", "Strongest", "Bend", "Full", "Net"]
CASES = [("Time for a layer, n places, a to b windows of k", "O(n · a · b · k)", "the same", "the same"), ("Weights of a layer", "O(a · b · k)", "independent of the photo", "the ordinary layer: O(n²)"), ("Examples needed", "few, if things move", "more", "without windows: every place has to be learned")]
MISTAKES = [("Forgetting on the way back that a window was used in many places", "Add up the blame of all places"), ("In the pooling, giving blame to all four", "Only the strongest gets some, for only it was heard"), ("Judging by the known digits", "Both know those by heart. Look at the new ones.")]
USE = ["Photos in which things may be anywhere"]
AVOID = ["Writing it by hand for real work: the library is a hundred times faster"]
EXERCISES = [("A window layer has 16 windows of 3 by 3 on a grey photo. How many weights are there?", "16·9 + 16 = 160."), ("Why does the ordinary network know 99% of the old digits, but only 68% of the new ones?", "It has learned which points are dark together, and not what a digit looks like."), ("What is the size after a 14 by 14 sheet has passed a window of 3 and a pooling?", "12 by 12, and then 6 by 6.")]
SOURCES = ["LeCun and others, *Gradient-Based Learning Applied to Document Recognition*, 1998.", "The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 0


def sheet(i):
    X = moved_digits()[0]
    return dict(type="heat", rows=[[round(float(v), 2) for v in r] for r in X[i]], cell=13, cell_h=13, top=1, text=False)


def steps():
    return [
        step("Digits anywhere on the sheet", "Digits that wander",
             """Our digits used to sit neatly in the middle. But real people write wherever they like: at the top, at the bottom, further to the right. So we put each digit on a larger sheet, at a random place. For you, a six stays a six, wherever it is. For an ordinary network, it is something completely new every time, because it looks at each point by itself. If a point at the top left was dark before, it is now light, and it no longer recognises anything. How can we give it your calm view of
             things?""", dict(type="group", items=[sheet(i) for i in range(4)]), "a digit may be anywhere"),
        step("The way through the network", "Look, choose, look again, decide",
             """We take what we already know, and put it in a row. First, sixteen windows slide over the sheet. Then the bend. Then only the strongest answers are kept, so everything becomes half as large. After that, the same again, with thirty-two windows, which look at the answers of the first ones. At the end, an ordinary layer decides which digit it is. So the picture gets smaller and smaller, and the stack of answers thicker and thicker. From where something is, it becomes what it
             is.""", flow(("16 windows", "cold"), ("strongest", None), ("32 windows", "hi"), ("strongest", None), ("which digit?", "ok"), box_w=115), "smaller and smaller, but thicker and thicker"),
        step("Weights", "Half as many weights",
             """You might think that such a network must be much larger. It is the other way round! The network with windows has about six thousand weights, and the ordinary one more than thirteen thousand. The reason is that the windows are used again and again, at each place of the sheet. Whatever a window has learned at the top left, it also knows at the bottom right. It does not have to learn the same thing a hundred times. When learning, all places together send their blame to the same few weights. So they learn very
             quickly.""", bars([("with windows", 6090, "ok", "6,090"), ("without", 13258, "bad", "13,258")], w=300, title="weights"), "learned once, used everywhere"),
        step("Both learn", "The race",
             """Now both of them learn with the same digits. In the end, both know the old ones by heart: ninety-nine and one hundred percent. If you only looked at that, you would think that they are equally good. But then come five hundred new digits. The ordinary network reads only sixty-eight percent of them correctly. The one with windows, ninety-one! The ordinary one has just remembered which points are dark together. The other has understood what a digit is made of: strokes, curves and
             corners.""", bars([("without windows: known", 99.2, None, "99%"), ("without windows: new", 68.2, "bad", "68%"), ("with windows: known", 100, None, "100%"), ("with windows: new", 91, "ok", "91%")], w=270, top=100, title="read correctly"), "both know the old ones, but only one reads new ones"),
        step("Move a digit by one point", "One small step to the side",
             """We try something mean. We move each new digit by one single point to the right. You would not even notice. Does the network give the same answer as before? The ordinary one does so in only sixty percent of the cases, so it is very easily confused. The one with windows, in eighty-four. That is much better, but not perfect, because the last layer still remembers a little where something was. Such small tests are very useful. They show whether a network has understood something, or only looks as if it
             had.""", bars([("without windows", 60, "bad", "60%"), ("with windows", 84, "ok", "84%")], w=300, top=100, title="still the same answer"), "a tiny step reveals a lot"),
        step("The way through the network", "What to remember",
             """To sum up. A network for seeing has two parts. In front, windows slide over the picture, and only the strongest answers are kept, several times in a row. At the end, an ordinary layer decides. Because the windows are used everywhere, few weights are enough, and it hardly matters where something is. The blame walks back through all the layers as always. With this kind of network, computers learned to see. In the next step, we let the library do the work, and go a good deal
             further.""", flow(("look", "cold"), ("choose", None), ("look again", "hi"), ("decide", "ok"), box_w=125), "windows in front, a decision at the end"),
    ]
