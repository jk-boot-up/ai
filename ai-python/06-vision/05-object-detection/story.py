"""The story of a camera that must find every car."""

from course import bars, flow, step
from street import street

TITLE = "Object Detection"
SUBTITLE = "Not only whether there is a car, but where, how large, and how many. In one single look."
ABOUT = """
So far, a network said what is in a photo. A camera above a street needs more: where are the cars, how large are they, and are there one or three?

The trick is to cut the photo into squares, and to ask each of them the same five questions. Everything is found in one look, and that is fast enough for a video.
"""
WORDS = [("bounding box", "the frame around a thing: middle, width, height"), ("intersection over union", "the shared area of two boxes, divided by the area of both together"), ("confidence", "how sure the network is"), ("non-maximum suppression", "of several boxes on the same thing, only the surest one stays"), ("precision", "how many of the reports are right"), ("recall", "how many of the cars were found")]
CODE = ["Finder", "answers", "overlap", "only_the_best", "check"]
CASES = [("Time for one photo", "O(points): one look", "O(points)", "O(points)"), ("Keeping the best of k boxes", "O(k)", "O(k · kept)", "O(k²)"), ("Two cars in the same square", "fine, if they are in different ones", "rare", "one of them is lost")]
MISTAKES = [("Nearly all squares are empty, so the network always says no", "Let the squares with a car count more"), ("Asking empty squares where the car is", "Only ask those that have one"), ("Counting two boxes on the same car as two hits", "Every car counts once. The rest are false alarms.")]
BIGGER = "Real detectors such as YOLO or RT-DETR work in the same way with 20 to 100 million weights and know 80 kinds of things. Their small versions also run on 8 GB, but training them takes a graphics card with at least 12 GB for some days."
USE = ["Counting, finding, following: cars, people, screws, cells"]
AVOID = ["If you only want to know whether there is something in the photo at all"]
EXERCISES = [("Two boxes of 10 by 10 are moved by half against each other. How well do they fit?", "50 shared, 150 together: 0.33."), ("Would you choose 10% or 95% for an emergency brake?", "A low one. A false alarm is better than an accident."), ("What happens if the middles of two cars lie in the same square?", "Only one of them can be reported. Real detectors use finer squares, or several boxes for each.")]
SOURCES = ["Redmon and others, *You Only Look Once*, 2016."]
HERO = 1


def picture(i, boxes=False):
    X, B = street(20, 1)
    rows = [[round(float(v), 1) for v in r] for r in X[i, 0]]
    return dict(type="heat", rows=rows, cell=6, cell_h=6, top=1, text=False)


def steps():
    _, B = street(20, 1)
    k = max(range(20), key=lambda i: len(B[i]))
    cells = [["" for _ in range(6)] for _ in range(6)]
    marks = {}
    for x, y, _, _ in B[k].tolist():
        cells[int(y // 8)][int(x // 8)] = "car"
        marks[f"{int(y // 8)},{int(x // 8)}"] = "ok"
    return [
        step("A camera above the street", "What, where, and how many?",
             """A camera hangs above a street, and counts the cars. Until now, our networks could only say: there is a car in the photo. That is not enough here. There can be one car or three, large or small, on the left or on the right. For each of them, we want a frame: where is the middle, how wide is it, and how high? Bins and trees also stand at the roadside, and they must not be counted. For a child, this is easy. How do you ask a network such a
             question?""", dict(type="group", items=[picture(k), picture(0), picture(2)]), "cars, bins and trees"),
        step("A camera above the street", "Five questions for each square",
             """The idea: we lay a grid over the photo, with six times six squares. Each square gets the same five questions. Is the middle of a car inside you? If so, where exactly, further left or right, higher or lower? And how wide and how high is the car? That makes five numbers for each square. The network looks at the photo once, and answers all of them at the same time. It does not have to search from place to place. That is why it is fast enough for a video, thirty pictures in every
             second.""", dict(type="group", items=[picture(k), dict(type="grid", rows=cells, cell_w=46, cell_h=46, marks=marks)]), "in which square is the middle of a car?"),
        step("How well do two boxes fit", "How well does it fit?",
             """When is a frame right? It will never fit exactly to the point. So we measure how well two frames fit. We take the area that both of them share, and divide it by the area that they cover together. The same frame gives one. If it is moved by a fifth, it is zero point six seven. If it is moved by half, only zero point three three. If they do not touch, it is zero. Usually, people say: from one half on, the car counts as found. This measure is strict, and you will meet it again and
             again.""", bars([("the same", 1, "ok", "1.00"), ("moved by a fifth", .67, "ok", "0.67"), ("moved by half", .33, "bad", "0.33"), ("somewhere else", 0, "bad", "0.00")], w=290, top=1), "the shared area, divided by both together"),
        step("It learns", "Careful, nearly everything is empty",
             """There is a trap in the training. Only four of a hundred squares contain the middle of a car. All the others are empty. A lazy network would simply always say: no car here. Then it would be right in ninety-six percent of all squares, and completely useless. So squares with a car count three times as much. And an empty square is not asked how large its car is, because there is no sensible answer. After twelve rounds, the mistake is almost
             gone.""", bars([("empty squares", 95.6, None, "95.6%"), ("squares with a car", 4.4, "ok", "4.4%")], w=300, top=100), "rare things must count more"),
        step("Several boxes for one car", "Two frames, one car",
             """Now it finds cars. But sometimes two squares next to each other report the same car, because its middle lies right on the line. In two hundred streets, there are three hundred and seventeen frames, but only three hundred and eight cars. So we tidy up. We take the frame of which the network is most sure. Everything that overlaps with it strongly must be the same car, and is thrown away. Then we take the next one. After that, there are three hundred and three left. It is not perfect, but very
             close.""", flow(("the surest frame", "ok"), ("throw away what overlaps", "bad"), ("the next one", "hi"), back="until none is left", box_w=185), "of several frames, only the surest stays"),
        step("How sure must it be", "How sure must it be?",
             """The network says for each frame how sure it is. From what point do we believe it? If we only take what is ninety-five percent sure, everything reported is really a car. But one in six cars is missed. If we already believe it at ten percent, it finds practically all of them. In our simple streets, there are hardly any false alarms even then, but in the real world there would be. So it depends on the task. An emergency brake should rather brake once too often. A camera that sends out fines should be very
             sure.""", bars([("at least 10% sure", 100, "ok", "all found"), ("at least 50% sure", 98, "ok", "98%"), ("at least 95% sure", 84, "bad", "84%")], w=280, top=100, title="cars that were found"), "the stricter, the more are missed"),
        step("A camera above the street", "What to remember",
             """To sum up. To find things in a photo, lay a grid over it, and ask each square: is a middle inside you, where exactly, and how large is the thing? The network answers everything in one look. How well a frame fits is told by the shared area divided by both together. If several frames lie on one thing, only the surest one stays. And how sure it has to be depends on what is worse for you: a false alarm, or a car that was
             missed.""", flow(("one look", "cold"), ("a frame for each middle", "hi"), ("keep the surest", "ok"), box_w=175), "one look for the whole street"),
    ]
