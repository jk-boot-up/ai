"""The story of a door that is only eight numbers wide."""

from functools import cache

from course import bars, flow, step
from door import Squeezer, digits, learn

TITLE = "Autoencoder"
SUBTITLE = "A picture has to go through a narrow door, and come out again on the other side. What is the most important thing about it?"
ABOUT = """
Up to now, our networks have recognised things. From here on, they create them. The first step is to understand what makes a picture what it is.

For that, we force a network to describe a digit with only eight numbers, and to paint it again from those. Nobody needs to give any answers: the goal is the picture itself.
"""
WORDS = [("autoencoder", "packs something, and unpacks it again"), ("encoder", "the first half: packs"), ("decoder", "the second half: unpacks"), ("latent code", "the few numbers in between"), ("bottleneck", "the narrow door"), ("reconstruction error", "how far the unpacked picture is from the original")]
CODE = ["Squeezer", "Squeezer.pack", "Squeezer.unpack", "Squeezer.slopes", "learn", "off"]
CASES = [("Time for one picture, p points, inner size h, door k", "O(p · h + h · k)", "the same", "the same"), ("Space for a packed picture", "O(k)", "O(k)", "O(k)"), ("Error", "small, for what it knows", "grows with a narrower door", "huge, for strange things")]
MISTAKES = [("A door as wide as the picture", "Then it can simply let everything through, and learns nothing"), ("Using it like a zip program", "It only works for things like those in the training, and it loses details"), ("Testing with the training pictures", "Then you do not notice whether it has learned them by heart")]
USE = ["Finding faults and unusual things", "Making data smaller before going on with them", "As the first stage of large picture models"]
AVOID = ["If every detail has to be kept"]
EXERCISES = [("A digit has 64 points, and 8 numbers go through the door. How many times smaller is that?", "8 times."), ("Why does the noise come out so badly?", "It never learned to describe noise. There is nothing in it that one could sum up."), ("What does the network give if the door is closed (0 numbers)?", "Always the same picture: the average of all digits.")]
SOURCES = ["Rumelhart, Hinton and Williams, 1986; Hinton and Salakhutdinov, *Reducing the Dimensionality of Data with Neural Networks*, 2006. The digits come with scikit-learn."]
HERO = 1


def heat(x, title=None, cell=17):
    """An 8 by 8 picture as grey squares."""
    d = dict(type="heat", rows=[[round(min(max(float(v), 0), 1), 2) for v in row] for row in x.reshape(8, 8)], cell=cell, text=False, top=1.0)
    return d | ({"title": title} if title else {})


@cache
def shown():
    x, _, tx, ty = digits()
    s = Squeezer(8)
    learn(s, x, 40)
    i = int((ty == 3).argmax())
    return tx[i], s.both(tx[i:i + 1])[0], tx[i].reshape(8, 8).T.ravel(), s.both(tx[i].reshape(8, 8).T.reshape(1, 64))[0]


def steps():
    a, b, c, d = shown()
    return [
        step("Through the narrow door", "Describe it on the telephone",
             """Imagine that you have a drawing in front of you, and a friend on the telephone. Your friend has to draw the same thing, but you may say only eight numbers. What do you say? Certainly not how dark each point is, for there are sixty-four of them. You would say: it is a three, a bit slanted, rather thin. You would look for what is important. We force a network to do exactly this. A picture goes in on the left. In the middle is a door that lets only eight numbers through. On the right, the same picture should come
             out.""", flow(("64 numbers", "cold"), ("8 numbers", "hi"), ("64 numbers", "ok"), box_w=140), "say only what is important"),
        step("Through the narrow door", "The goal is the picture itself",
             """Who tells the network what is right? Nobody has to! The right answer is the picture that went in. So we only compare the front with the back, and correct the weights, as we always do. At the beginning, each point is off by zero point six on average. That is pure nonsense. After the training, it is zero point one four. The first half of the network has learned to pack, and the second half has learned to unpack. They have invented a secret language of their own for that, and we never told them which
             one.""", bars([("before", .61, "bad", "0.61"), ("after", .14, "ok", "0.14")], w=290, title="how far each point is off"), "nobody has to write any answers"),
        step("In front and behind", "In front and behind",
             """Here is a three that the network has never seen before. It goes through the door, and comes out on the other side. It is still a three! It is slanted in the same way, and even the curve at the bottom is there. But the edges are softer, a little as if you had taken off your glasses. The door was too narrow for the fine details. Between the two pictures, there were only eight numbers, for example zero point seven, and minus zero point five. In these eight numbers, there is everything that makes this three what it
             is.""", dict(type="group", items=[heat(a, "in front of the door"), heat(b, "behind it")]), "a little softer, but still the same three"),
        step("How wide is the door", "How wide should the door be?",
             """If we close the door completely, the network can only ever show one and the same picture: the average of all digits. That is off by zero point two seven. With two numbers, it gets a little better. With eight, it is half as much as at the beginning. With thirty-two, nearly everything is right again. So a wider door gives better pictures. Then why not make it as wide as possible? Because the network could then simply pass everything through, without understanding anything. It has to be a bit tight, or it does not
             learn.""", bars([("closed", .271, "bad", "0.27"), ("2 numbers", .217, "hi", "0.22"), ("8 numbers", .144, "ok", "0.14"), ("32 numbers", .055, "ok", "0.06")], w=290, title="how far each point is off"), "it has to be a little tight"),
        step("The code knows more than the points", "The eight numbers are clever",
             """What are these eight numbers worth? We take a new digit and look for the one that is most similar to it, comparing only the codes. In ninety-six percent of the cases, it is the same digit. And we never told the network that there are ten different digits! It only had to describe pictures briefly. But whoever wants to be brief has to notice what they have in common. So the threes ended up close to other threes, all by themselves. A good short description is always a kind of understanding,
             too.""", flow(("be brief", "cold"), ("find what is common", "hi"), ("understand", "ok"), box_w=160), "whoever wants to be brief must understand"),
        step("Something is wrong here", "Something is wrong here",
             """This gives us a practical alarm system. The network can only describe things that it knows. If we put in a digit that has been tilted onto its side, it comes out completely wrong. The error jumps from zero point one four to zero point five. With pure noise, it is just as bad. So if something comes through the door badly, it was probably unusual. In this way, people find faulty parts on an assembly line, or strange payments on a bank account. You do not have to know beforehand what a fault looks
             like!""", dict(type="group", items=[heat(c, "tilted, in front"), heat(d, "behind the door")]), "what it does not know comes out wrong"),
        step("Through the narrow door", "What to remember",
             """To sum up. An autoencoder packs a picture into a few numbers, and unpacks it again. The goal is the picture itself, so nobody has to write any answers. The narrow door forces it to find what is important. The few numbers in the middle often say more than all the points together. And if something comes out badly, it was probably unusual. Now a tempting thought. If the second half can paint a picture from eight numbers, what happens if we simply think up eight numbers
             ourselves?""", flow(("pack", "cold"), ("a few numbers", "hi"), ("unpack", "ok"), box_w=140), "pack, squeeze through, unpack"),
    ]
