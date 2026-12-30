"""The story of a painter who listens."""

from functools import cache

import torch
from course import bars, flow, step
from wish import Painter, learn, paint, picture

TITLE = "Pictures from Words"
SUBTITLE = "A blue square at the bottom left. The painter has never seen one, but it knows what blue is, and what a square is."
ABOUT = """
This is the last project about creating pictures, and everything comes together here: words that become numbers, and noise that becomes a picture.

The painter reads your wish at every step. And it can do something astonishing: put things together that it has never seen together before.
"""
WORDS = [("text-to-image", "a picture from a description"), ("conditioning", "the wish, which the painter reads at every step"), ("guidance", "how strictly it follows the wish"), ("compositionality", "putting known things together in a new way"), ("prompt", "the description that you type in")]
CODE = ["picture", "Painter", "learn", "paint", "recognise"]
CASES = [("Time for one picture, k steps, w weights", "O(k · w)", "O(2 · k · w), because it asks twice", "the same"), ("Space", "O(w)", "O(w)", "O(w)"), ("Does it obey", "known words in a familiar form: yes", "new combinations: yes, after enough examples", "words it has never read: no")]
BIGGER = "The large ones have billions of weights, a language model for reading the wish, and have seen hundreds of millions of pictures. To train one takes hundreds of graphics chips. To use a small ready-made one, 8 GB are just enough."
MISTAKES = [("Never hiding the wish in training", "Then it cannot say what it would paint without one, and there is nothing to compare with"), ("Following the wish too strictly", "In large models, the pictures become garish and stiff"), ("Too few different examples", "With 3 colours and 4 shapes, our painter mixed things up. With 5 and 6, it got everything right.")]
USE = ["Drafts, illustrations, ideas"]
AVOID = ["Pictures that are to prove something", "Imitating real people or living artists without their consent"]
EXERCISES = [("There are 5 colours, 6 shapes and 4 places. How many wishes are possible?", "5 · 6 · 4 = 120."), ("Without the wish, the direction is 1, and with it 3. Where does strength 2 lead?", "1 + 2 · (3 - 1) = 5."), ("Why does it not know what a purple star is?", "It has never read these words, or seen such a picture.")]
SOURCES = ["Rombach and others, *High-Resolution Image Synthesis with Latent Diffusion Models*, 2022; Ho and Salimans, *Classifier-Free Diffusion Guidance*, 2022."]
HERO = 3
PAPER = torch.tensor([(1.0, 1.0, 1.0), (1.0, .1, .1), (.1, .8, .2), (.1, .3, 1.0), (1.0, .85, 0.0), (0.0, 0.0, 0.0)])


@cache
def shown():
    torch.set_num_threads(1)
    net = Painter()
    learn(net, 1600)
    return paint(net, ["a green cross at the top left", "a blue ring at the bottom right", "a blue square at the bottom left", "a red cross at the top right"])


def drawing(x, mark):
    """A small picture of 9 by 9 points. The letters say which colour it is."""
    near = [torch.cdist(row, PAPER).argmin(1).tolist() for row in x.view(9, 9, 3)]
    return dict(type="grid", rows=[["" if not v else "RGBYK"[v - 1] for v in row] for row in near], cell_w=19, cell_h=19,
                marks={f"{r},{c}": mark for r, row in enumerate(near) for c, v in enumerate(row) if v})


def steps():
    a, b, c, d = shown()
    return [
        step("Pictures and their descriptions", "Pictures and their descriptions",
             """You type a few words, and a machine paints a picture. How does it know what you want? It has learned with pairs: a picture, and the description that belongs to it. We build a small world for that. There are five colours, six shapes and four corners. A green cross at the top left. A yellow ring at the bottom right. Our painter gets to see one hundred such pictures. But we hide some of them, on purpose. It never sees a red cross, a green ring, or a blue square. Remember that, because we will come back to
             it.""", dict(type="group", items=[drawing(picture(("green", "cross", ("top", "left"))), "ok"), drawing(picture(("yellow", "ring", ("bottom", "right"))), "hi")]), "a picture, and the words that go with it"),
        step("Tell it what to draw", "The wish is read at every step",
             """The painter works as you know it: from noise to a picture, step by step, always asking for the direction. The only new thing is that it gets your sentence along with it. The words become numbers, and these are added in every part of the network. So at each step, it does not only ask, which way is a picture? It asks, which way is this picture? In the noise at the beginning, there is neither green nor a cross. But your words pull it gently in the right direction, and step by step, what you wished for
             appears.""", flow(("your words", "hi"), ("noise", "bad"), ("the direction", "cold"), ("your picture", "ok"), box_w=125), "your words pull in the right direction"),
        step("Tell it what to draw", "It listens!",
             """We say: a green cross at the top left. And there it is, clean and in the right place. We say: a blue ring at the bottom right. It is there, too. None of these pictures is stored anywhere. Each one has been made fresh from random noise. If you ask twice, you get two slightly different ones. The painter has found out by itself which word means what. Nobody told it that green is a colour and cross is a shape. It has only noticed that, whenever this word was there, the picture looked like
             that.""", dict(type="group", items=[drawing(a, "ok"), drawing(b, "cold")]), "what was wished for has appeared"),
        step("Something it has never seen", "Something it has never seen",
             """Now comes the best part. Do you remember what we have hidden? We wish for a blue square, and a red cross. The painter has never seen either of them in its life. And it paints them without a mistake! In two hundred attempts, the colour, the shape and the place were right every time. It knows blue from the blue rings, and it knows squares from the red squares. It puts the two together. That is why large machines can paint an astronaut on a horse. They have never seen one either. But they know astronauts, and they know
             horses.""", dict(type="group", items=[drawing(c, "cold"), drawing(d, "bad")]), "put together from what it knows"),
        step("Something it has never seen", "It takes enough variety",
             """That did not work straight away, to be honest. In a first attempt, our world had only three colours and four shapes. The painter then mixed things up. Asked for a red cross, it painted a red bar with green corners! With so few examples, it had learned whole pictures, and not their parts. Only when there were more colours and more shapes did it understand that these are two separate things. Variety in the examples is worth more than sheer quantity. Children, too, only understand what blue means when they have seen many different blue
             things.""", flow(("few kinds: whole pictures", "bad"), ("many kinds: the parts", "ok"), box_w=190), "variety teaches the parts"),
        step("Does it obey", "How strictly should it obey?",
             """There is one more wheel. At every step, the painter asks itself twice: where would I go with the wish, and where without it? The difference is exactly what your words change. You can make this difference stronger. With strength zero, it does not listen at all. Only one percent then happen to be right. With strength one or two, everything is right here. With large machines, more strength means that it follows your words more closely. But if you overdo it, the pictures become garish and stiff, like somebody who tries much too hard to
             please.""", bars([("does not listen", 1, "bad", "1%"), ("normal", 100, "ok", "100%"), ("twice as strong", 100, "ok", "100%")], w=280, top=100, title="shows what was wished for"), "with the wish, without it, and the difference"),
        step("Tell it what to draw", "What to remember",
             """To sum up. A painter learns from pictures and their descriptions. Later, it reads your wish at every step, on the way from the noise to the picture. It can put things together that it has never seen together, if there was enough variety in its examples. With a wheel, you decide how closely it follows your words. And please use it honestly: say that a machine painted it, and respect other people. With that, our machines can read, write and paint. In the next chapter, we go back to the language models, and make them really
             useful.""", flow(("words", "hi"), ("noise", "bad"), ("a picture that nobody knows", "ok"), box_w=165), "known things, put together anew"),
    ]
