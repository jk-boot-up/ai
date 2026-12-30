"""The story of clouds that fill the gaps on a map."""

from functools import cache

import torch
from course import bars, flow, step
from invent import Inventor, Judge, digits, learn

TITLE = "Variational Autoencoder"
SUBTITLE = "If every digit is a little cloud and not a point, there are no gaps on the map. Then you can point anywhere, and get a digit."
ABOUT = """
The narrow door gave us a map with gaps. Whoever pointed at it blindly got a blot.

This project closes the gaps. Every picture is packed into a small cloud, and all the clouds are pulled together gently in the middle. After that, ninety-six of a hundred invented pictures are real digits, which nobody ever wrote.
"""
WORDS = [("variational autoencoder", "a squeezer that packs into clouds"), ("sampling", "taking a random place, and unpacking it"), ("KL divergence", "how far a cloud is from the one in the middle"), ("generative model", "a model that can invent new things"), ("trade-off", "you cannot have everything: exact pictures and a tidy map")]
CODE = ["Inventor", "Inventor.cloud", "Inventor.loss", "Inventor.invent", "Judge", "learn"]
CASES = [("Time to invent one picture, p points, inner size h", "O(h² + h · p)", "the same", "the same"), ("Space", "O(weights)", "O(weights)", "O(weights)"), ("Invented pictures", "good balance: nearly all clear", "too little order: gaps", "too much order: all the same grey")]
MISTAKES = [("Pulling too hard to the middle", "Then all clouds lie on top of each other, and nobody can tell what was packed"), ("Not pulling at all", "Then the clouds shrink to points, and the gaps are back"), ("Throwing the dice without a trick", "Take the middle plus width times chance. Then the blame can flow back through it.")]
USE = ["Inventing similar things, walking between pictures, and as the first stage of large picture models"]
AVOID = ["If the pictures have to be very sharp: they are always a little soft"]
EXERCISES = [("The middle is 1.0, the width 0.2, and the dice show -1.5. Which place is it?", "1.0 + 0.2 · (-1.5) = 0.7."), ("Why do clouds close the gaps?", "Each one covers an area, and everything in it has to make sense."), ("How do we check that it does not simply copy?", "By measuring the distance to all digits in the book.")]
SOURCES = ["Kingma and Welling, *Auto-Encoding Variational Bayes*, 2014. The digits come with scikit-learn."]
HERO = 3


def heat(x, title=None, cell=17):
    """An 8 by 8 picture as grey squares."""
    d = dict(type="heat", rows=[[round(min(max(float(v), 0), 1), 2) for v in row] for row in x.reshape(8, 8)], cell=cell, text=False, top=1.0)
    return d | ({"title": title} if title else {})


@cache
def shown():
    torch.set_num_threads(1)
    x, y, tx, ty = digits()
    net, points = Inventor(), Inventor(tidy=0.0)
    learn(net, x, 70)
    learn(points, x, 30)
    new = net.invent(100, 4)
    with torch.no_grad():
        a, b = (net.cloud(tx[(ty == d).nonzero()[0, 0]][None])[0] for d in (3, 8))
        return new[Judge(x, y).sees(new)[0]][:4], points.invent(3, 1), [net.unpack(a + t * (b - a))[0] for t in (0, .5, 1)]


def steps():
    new, blots, walk = shown()
    return [
        step("A map with gaps", "A map with gaps",
             """The last network drew a map of all digits. But when we pointed at it blindly, we got a blot. Of a thousand such attempts, only three percent were clear digits. How do we know that? We have a strict judge with a file of real digits. A picture only counts if it is as close to a real one as real ones are to each other. The judge accepts nine out of ten real new digits, and no noise at all. So now we have a fair measure, and a clear goal. We want to point anywhere on the map, and always hit a
             digit.""", dict(type="group", items=[heat(b) for b in blots]), "blots from the gaps on the map"),
        step("A cloud in place of a point", "A cloud in place of a point",
             """The idea is wonderfully simple. We do not pack a digit into a point, but into a small cloud. The network says: it lives about here, give or take a little. Then we throw a dice, and choose some place inside this cloud. And from there, the digit has to be painted again. What happens? The network never knows exactly which place will be taken. So everything around it has to make sense, too. The point has become an area. And where there used to be empty land between the digits, there are now clouds that touch each
             other.""", flow(("lives about here", "cold"), ("throw a dice", "hi"), ("still the same digit", "ok"), box_w=160), "everything nearby has to make sense"),
        step("A cloud in place of a point", "Pulled to the middle",
             """But the network is clever, and tries to cheat. It could make its clouds tiny, or push them very far apart. Then we would have gaps again. So there is a second rule. Every cloud that lies far from the middle, or that is too small, costs something. It is like a rubber band that gently pulls everything together. Without it, the map reached up to nine. With it, only up to three. All the digits now live close together in one dense town. And we know where this town is. So we also know where to point if we want something
             new.""", bars([("points", 9, "bad", "9"), ("clouds", 3, "ok", "3")], w=290, title="how far the map reaches"), "one dense town, without gaps"),
        step("Digits that nobody ever wrote", "Digits that nobody ever wrote",
             """Now we close our eyes and point. Out come digits! Ninety-six of a hundred are clear, and all ten kinds are among them. With points, it was only three. But perhaps it has only copied from its book? We compare each one with all fourteen hundred real digits. Not a single one of three hundred is a copy. So these digits have never existed before. No hand has ever written them. For the first time in this course, a machine has created something new, and has not only recognised what was already
             there.""", dict(type="group", items=[heat(n) for n in new]), "no hand has ever written them"),
        step("A walk from one digit to another", "A walk without falling into a hole",
             """Do you remember the walk from the one to the zero? Now we walk from a three to an eight. The three slowly closes its curves, until it has become an eight. At every step, there is something sensible, for there are no more holes to fall into. People do that with faces: a young one slowly becomes an old one, or a serious one begins to smile. They also do it with new medicines. They begin with one that is known, take a small step, and look at what lives next door. Perhaps it works even
             better.""", dict(type="group", items=[heat(walk[0], "a three"), heat(walk[1], "halfway"), heat(walk[2], "an eight")]), "no holes on the way any more"),
        step("How tidy should it be", "Not too tidy, please",
             """How strong should the rubber band be? If it is too weak, seventy-five percent of the inventions are clear, for there are still gaps. If it is just right, it is more than ninety. And if it is far too strong? Then not a single one is clear any more. All the clouds lie on top of each other, and nobody can tell which digit was packed. So everything comes out as the same grey mash. There is a price in the middle, too. The pictures always stay a little soft. You have to choose between exact and
             orderly.""", bars([("a weak band", 75, "hi", "75%"), ("just right", 92, "ok", "92%"), ("far too strong", 0, "bad", "0%")], w=290, top=100, title="clear inventions"), "as with children: not too strict"),
        step("Digits that nobody ever wrote", "What to remember",
             """To sum up. Pack every picture into a small cloud, and not into a point. Then everything around it has to make sense, too. A gentle rubber band pulls all the clouds to the middle, so that there are no gaps. After that, you can point anywhere on the map, and you get something new that looks real. Not too weak, and not too strong: that is the art of it. The only thing that is still missing is sharpness, for these pictures are always a little soft. For that, we need somebody who looks very closely: an expert, and a forger who wants to fool
             them.""", flow(("clouds", "cold"), ("a rubber band", "hi"), ("point anywhere", "ok"), box_w=150), "a map without gaps"),
    ]
