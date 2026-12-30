"""The story of a map of digits, and of a washing machine for pictures."""

from functools import cache

import torch
from course import bars, flow, step
from door import Squeezer, digits, dirty, learn

TITLE = "Autoencoder with PyTorch"
SUBTITLE = "All digits on one map, a walk between a one and a zero, and a machine that washes dirty pictures."
ABOUT = """
With the library, the narrow door gets some more tasks. With only two numbers, we can draw a map on which every digit has a place.

And if dirty pictures go in and clean ones are to come out, the network becomes a washing machine. This idea will later lead to the best painting machines of all.
"""
WORDS = [("latent space", "the map on which every picture has a place"), ("interpolation", "walking from one place to another, and unpacking on the way"), ("denoising autoencoder", "dirty in, clean out"), ("prior", "an idea of what real pictures look like"), ("noise", "random dirt")]
CODE = ["Squeezer", "dirty", "learn", "off"]
CASES = [("Time for one picture, p points, inner size h", "O(p · h + h²)", "the same", "the same"), ("Space for the weights", "O(p · h + h²)", "the same", "the same"), ("Cleaning", "what it knows: well", "strong dirt: it guesses", "strange pictures: it paints over them")]
MISTAKES = [("Washing again and again", "Each time, a few details are lost"), ("Trusting a cleaned picture blindly", "It shows what is likely, and not what was there. In medicine, that is dangerous."), ("Inventing pictures from random numbers with it", "There are gaps on the map. The next project closes them.")]
USE = ["Removing noise from pictures and sound", "Drawing maps of data"]
AVOID = ["For inventing new pictures"]
EXERCISES = [("Why does a clean picture have to be the goal, and not the dirty one?", "Otherwise, it would learn to paint the dirt as well."), ("Home of the 0 is at 2 and 0, home of the 3 at -1 and 0. Where does a picture at 1.5 and 0.2 belong?", "To the 0: it is closer."), ("Why does the error grow if one washes five times?", "The clean pictures are treated as if they were dirty, and lose their details.")]
SOURCES = ["Vincent and others, *Extracting and Composing Robust Features with Denoising Autoencoders*, 2008. The digits come with scikit-learn."]
HERO = 2


def heat(x, title=None, cell=17):
    """An 8 by 8 picture as grey squares."""
    d = dict(type="heat", rows=[[round(min(max(float(v), 0), 1), 2) for v in row] for row in x.reshape(8, 8)], cell=cell, text=False, top=1.0)
    return d | ({"title": title} if title else {})


@cache
def shown():
    torch.set_num_threads(1)
    x, _, tx, ty = digits()
    net, clean = Squeezer(), Squeezer(24)
    learn(net, x, 40)
    learn(clean, x, 40, noise=0.35)
    z = dirty(tx, 0.35, torch.Generator().manual_seed(5))
    with torch.no_grad():
        p, q = (net.pack(tx[(ty == d).nonzero()[0, 0]][None]) for d in (1, 0))
        return [net.unpack(v)[0] for v in (p, (p + q) / 2, q)], (tx[4], z[4], clean(z[4:5])[0])


def steps():
    walk, wash = shown()
    home = [(1.9, -.2), (-4.7, 4), (-2.4, 3.4), (-.6, -.1), (3, 3.4), (-1.6, -.1), (0, 3.7), (-6.6, -1.6), (-2, 1.2), (.2, -.3)]
    return [
        step("A map of all digits", "A map of all digits",
             """What if only two numbers fit through the door? Two numbers are a place on a map: so far to the right, and so far up. So every digit gets a place to live. We let the network choose freely who lives where. The ones live far out on the left, at the top. The sevens live on the left, further down. And in the middle, it is crowded: threes, fives and nines share the same streets, for they do look alike. With only two numbers, seventy-eight percent live closest to the right home. Nobody told the network that there are
             digits at all.""", dict(type="chart", x=(-8, 4.5), y=(-2.8, 5), h=250, xticks=[], yticks=[], points=[(a, b, "hi", str(i)) for i, (a, b) in enumerate(home)]), "whoever looks alike lives close together"),
        step("What lies between two digits", "A walk across the map",
             """On a map, you can go for a walk. We begin at a one, and walk in a straight line to a zero. On the way, we stop and unpack what lives there. In the middle, something strange comes out: a fat one, which is just about to open up in the middle. It is neither a one nor a zero, and nobody has ever written it. In the same way, you can walk between two faces, or between two melodies. But be careful, the network has never been told to make sense of these places between the digits. Sometimes, only nonsense lives
             there.""", dict(type="group", items=[heat(walk[0], "a one"), heat(walk[1], "halfway"), heat(walk[2], "a zero")]), "what lives halfway?"),
        step("Dirty in, clean out", "Dirty in, clean out",
             """Now a trick with great consequences. We sprinkle dirt onto the pictures, random noise. The dirty picture goes in. But the goal is the clean one! What does the network have to learn for that? It has to know what digits usually look like. Only then can it decide what belongs to the digit, and what is dirt. It is like finding a word in a bad telephone line. You do not hear every sound, but you know which words there are. The picture comes out clean, without anybody having told it what dirt
             is.""", dict(type="group", items=[heat(wash[0], "the original"), heat(wash[1], "dirty"), heat(wash[2], "washed")]), "it knows what digits usually look like"),
        step("Dirty in, clean out", "Practice makes the difference",
             """Does every squeezer do this by itself? We compare. The dirty pictures are off by zero point two six. A network that has only seen clean pictures in its life makes zero point two one of that. The other one, which has practised with dirt, reaches zero point one five. So it is worth practising with exactly the difficulties that come later. This is how the noise is removed from photos taken at night, or from a call on a train. In every good telephone, there is a small washing machine of this
             kind.""", bars([("dirty", .26, "bad", "0.26"), ("never saw dirt", .21, "hi", "0.21"), ("practised with dirt", .15, "ok", "0.15")], w=290, title="how far each point is off"), "practise with what will come later"),
        step("Clean it twice", "Do not wash too often",
             """If washing once is good, is washing twice even better? No. After the first time, the error is zero point one five. After the second, it is already a little larger, and after five times, zero point two. As with a favourite pullover, a little gets lost with each wash. The network thinks that there must still be dirt, and wipes away fine details. But keep one question in mind. What if we told the network how dirty a picture still is? Then it could take away only a little each time. From this small question, the best painting machines of all have
             grown.""", bars([("once", .152, "ok", "0.15"), ("twice", .165, "hi", "0.17"), ("five times", .198, "bad", "0.20")], w=290, title="how far each point is off"), "a little gets lost each time"),
        step("Invent something new", "Can it invent?",
             """And now to our tempting thought. We think up twelve random numbers, and let the second half paint a picture from them. What comes out? Blots. Something that looks a bit like writing, but that nobody can read. Why? The map has large gaps. The network has only learned those places where real digits live. In between, there is a no-man's-land. If you point at the map with your eyes closed, you nearly always hit a gap. So to invent something, we need a map without any
             gaps.""", flow(("a random place", "cold"), ("probably a gap", "bad"), ("a blot", "bad"), box_w=150), "there are gaps on the map"),
        step("Dirty in, clean out", "What to remember",
             """To sum up. With a narrow door, a network draws a map on which similar things live close together. You can walk across it, and unpack what lies on the way. If you give it dirty pictures and ask for clean ones, it learns to wash, because it knows what real pictures look like. Practise with the dirt that will come later, and do not wash too often. But for inventing new pictures, this map has too many gaps. In the next project, we fill them, with a surprisingly simple idea: clouds in place of
             points.""", flow(("a map", "cold"), ("a walk", "hi"), ("a washing machine", "ok"), box_w=150), "one idea, and three uses"),
    ]
