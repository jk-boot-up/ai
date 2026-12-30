"""The story of a car that must know every point of the road."""

from course import bars, flow, step
from road import drive

TITLE = "Segmentation"
SUBTITLE = "Is this point road or not? For every single point. Look from far away, and then draw exactly."
ABOUT = """
A frame around a car is enough for counting. But a road does not fit into a frame. A self-driving car must know for each point of its camera whether it can drive there.

The network looks at the photo smaller and smaller, to understand the whole. Then it draws the answer larger and larger, and bridges bring back the fine details.
"""
WORDS = [("semantic segmentation", "a kind for every point of the photo"), ("mask", "a picture that says yes or no for every point"), ("encoder", "the way down: smaller, and more meaning"), ("decoder", "the way up: larger, and more exact"), ("skip connection, or bridge", "brings the fine details from the way down over to the way up"), ("U-Net", "this network, named after its shape")]
CODE = ["Painter", "OnlyLight", "fit", "border"]
CASES = [("Time, n points", "O(n)", "O(n)", "O(n)"), ("Space while learning", "O(n · width)", "O(n · width)", "O(n · width): the first, large layers need the most"), ("At the edge", "with bridges: sharp", "a few points off", "without bridges: blurred")]
MISTAKES = [("Only counting the points that are right", "If three quarters are not road, \"never road\" is already 75% right. Measure the fit."), ("The size of the photo cannot be halved several times", "Take a size that can be divided by 8, or add a border"), ("Bridges without enough depth", "Then it sees the edges, but does not know which side the road is on")]
BIGGER = "On photos of a real camera with 2,000 by 1,000 points, the same network needs about 30 million weights, and a graphics card with at least 16 GB for the training."
USE = ["Roads, organs in X-rays, fields on satellite photos, cutting people out of a video"]
AVOID = ["If a frame or a simple yes is enough: every point needs a label, and that is expensive"]
EXERCISES = [("The network says 10 points are road, truly there are 12, and 8 are in both. How well does it fit?", "8 / (10 + 12 - 8) = 0.57."), ("Why does brightness alone not work here?", "The sky is exactly as grey as the road."), ("What do the bridges carry?", "The large, exact pictures from the way down, before they were made smaller.")]
SOURCES = ["Ronneberger, Fischer and Brox, *U-Net*, 2015; Long, Shelhamer and Darrell, 2015."]
HERO = 2


def heat(p, cell=6):
    return dict(type="heat", rows=[[round(float(v), 1) for v in r] for r in p], cell=cell, cell_h=cell, top=1, text=False)


def steps():
    X, Y = drive(200, 1)
    return [
        step("Through the windscreen", "Where can I drive?",
             """A car drives by itself. Its camera sees a road that winds into the distance, meadows on both sides, the sky above, and sometimes a lamp post. The car must know for each point: is this road, or not? A frame does not help here, for a road is long, bent and narrow at the far end. We need a picture that says yes or no at every point. For each photo, a human being has painted such a picture by hand. That is tiring, but the network can learn from
             it.""", dict(type="group", items=[heat(X[0, 0]), heat(Y[0, 0]), heat(X[3, 0]), heat(Y[3, 0])]), "a photo, and next to it what is road"),
        step("Three painters", "Brightness is not enough",
             """Our first painter decides about each point only by its brightness. The road is grey, so everything grey is road. But the sky is just as grey! And the white lines on the road are not grey. So he paints half of the sky as road, or leaves out the road. He gets seventy-four percent of the points right. That sounds acceptable, until you notice something: if you always say no, you get seventy-five. Whether something is road depends on what is around
             it.""", bars([("never road", 75, None, "75%"), ("only the brightness", 74.3, "bad", "74%")], w=290, top=100, title="points that are right"), "a grey point can be sky as well"),
        step("The way through", "Look from far away",
             """So the network must see the whole. How do you do that? You step back. The photo gets smaller and smaller: thirty-two points, sixteen, eight, and in the end only four. In such a tiny picture, a single window sees everything at once: sky above, meadow on the left and right, a road in the middle. Now it knows what is where, but only very roughly. Then it goes back up, and the picture gets larger again, until it is as large as the photo. If you draw this way, it looks like a large letter
             U.""", flow(("32", "cold"), ("16", "cold"), ("4: sees everything", "hi"), ("16", "ok"), ("32", "ok"), box_w=115), "down to understand, up to draw"),
        step("Three painters", "The bridges",
             """But on the way down, the details got lost. The network knows that there is a road in the middle, but not exactly where its edge is. So we build bridges. On each level, the sharp picture from the way down is taken over to the way up. Now the painter has both: from below, he knows what it is, and from the side, where it is exactly. It is like painting a wall. First you decide from far away what goes where, and then you step up close with a fine
             brush.""", dict(type="grid", rows=[["32, sharp", "bridge", "32, exact"], ["16", "bridge", "16"], ["8", "bridge", "8"], ["", "4: the whole", ""]], cell_w=118, marks={"0,0": "cold", "1,0": "cold", "2,0": "cold", "3,1": "hi", "0,2": "ok", "1,2": "ok", "2,2": "ok", "0,1": "dim", "1,1": "dim", "2,1": "dim"}), "from below: what, from the side: where"),
        step("Three painters", "How well does it fit?",
             """We compare. Without the bridges, ninety-seven percent of the points are right, and with them ninety-nine. Is that all? No, look at the edge of the road. There, it is seventy-nine percent without bridges, and ninety-five with them. And that is just where it matters, because at the edge is the ditch! We also measure the fit, as with the frames: the shared area divided by both together. Whoever never says road gets zero there. With bridges, it is zero point nine
             seven.""", dict(type="grid", rows=[["74%", "0.19", "61%"], ["97%", "0.90", "79%"], ["99%", "0.97", "95%"]], row_labels=["brightness", "no bridges", "with bridges"], col_labels=["points", "fit", "at the edge"], cell_w=100, marks={"2,0": "ok", "2,1": "ok", "2,2": "ok", "0,1": "bad", "1,2": "hi"}), "at the edge, the difference is large"),
        step("A new photo", "Not only for roads",
             """This network was not invented for cars at all, but for medicine. It was supposed to find cells under a microscope, with only thirty labelled pictures. Today it shows doctors exactly where a tumour ends. It counts trees on photos from space. It cuts you out of the background in a video call. And later in this course, you will meet it again in a surprising place: the programs that paint pictures out of a sentence have such a U inside them. First look from far away, and then draw
             exactly.""", flow(("doctors", "cold"), ("photos from space", "hi"), ("video calls", "ok"), box_w=160), "the same shape for very different tasks"),
        step("The way through", "What to remember",
             """To sum up. In segmentation, every point of a photo gets an answer. For that, the network must know both what is there and exactly where. On the way down, the picture gets smaller, and it understands the whole. On the way up, it draws, and the bridges bring back the fine details. Do not only count the points that are right, but measure how well the areas fit, and look at the edge. Now our networks can see. Next, they are going to learn to
             read.""", flow(("understand the whole", "cold"), ("bring back the details", "hi"), ("draw exactly", "ok"), box_w=180), "look from far away, then draw exactly"),
    ]
