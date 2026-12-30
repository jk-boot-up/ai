"""The story of digits that appear out of the noise."""

from functools import cache

import torch
from course import bars, flow, step
from fog import Judge, Painter, digits, learn, paint, share

TITLE = "Diffusion with PyTorch"
SUBTITLE = "A network learns only one thing: which part of this is fog? After that, digits appear out of pure noise."
ABOUT = """
This is how the well-known painting machines work, only much smaller. A network gets a foggy picture, and says which part of it is fog.

The training is calm: one single error, which gets smaller and smaller. No duel, and no expert. That is why this method has replaced the forger and the expert in most places.
"""
WORDS = [("diffusion model", "paints by taking noise away step by step"), ("noise prediction", "the network says what the fog was"), ("time step", "how thick the fog is; the network is told that"), ("schedule", "how much picture and how much fog there is at which time"), ("sampler", "the way back: how to go from step to step")]
CODE = ["Painter", "share", "learn", "paint", "Judge"]
CASES = [("Time for one picture, k steps, w weights", "O(k · w)", "O(k · w)", "O(k · w)"), ("Space", "O(w)", "O(w)", "O(w)"), ("Clear pictures", "a few steps are enough here", "large pictures: 20 to 50 steps", "one step: only a blur")]
BIGGER = "The large painting machines have billions of weights, and were trained with hundreds of millions of pictures on hundreds of graphics chips. Ready-made small ones run on a computer with 8 GB, but slowly."
MISTAKES = [("Not telling the network how thick the fog is", "Then it does not know how much to take away"), ("Pictures from 0 to 1", "Take -1 to 1, so that picture and fog are of about the same size"), ("Stopping before the end", "The last bit of fog makes the difference between a blur and a digit")]
USE = ["Pictures, sound, videos, and new molecules"]
AVOID = ["If a picture must be ready in a flash: many steps take time"]
EXERCISES = [("A foggy point is 0.5, made of 0.8 times picture and 0.6 times fog. The fog was -0.5. What was the picture?", "(0.5 + 0.3) / 0.8 = 1.0."), ("Why are no copies among them?", "The network cannot remember everything. It has only understood what digits look like."), ("Why are the pictures not clear before the end?", "There is still fog in them, and the judge does not accept that.")]
SOURCES = ["Ho, Jain and Abbeel, *Denoising Diffusion Probabilistic Models*, 2020; Song, Meng and Ermon, *Denoising Diffusion Implicit Models*, 2021. The digits come with scikit-learn."]
HERO = 2


def heat(x, title=None, cell=17):
    """An 8 by 8 picture as grey squares."""
    d = dict(type="heat", rows=[[round(min(max(float(v), 0), 1), 2) for v in row] for row in x.reshape(8, 8)], cell=cell, text=False, top=1.0)
    return d | ({"title": title} if title else {})


@cache
def shown():
    torch.set_num_threads(1)
    x, y, _, _ = digits()
    net = Painter()
    noise = torch.randn(64, generator=torch.Generator().manual_seed(3))
    gone = [((a[0] * (2 * x[5] - 1) + b[0] * noise) + 1) / 2 for a, b in map(share, torch.tensor([[0.0], [0.3], [0.6], [1.0]]))]
    learn(net, x, 150)
    way = paint(net, 200)
    clear = Judge(x, y).sees(way[-1])[0].nonzero()[:, 0]
    return gone, [way[k][clear[0]] for k in (0, 19, 29, 39)], way[-1][clear[1:5]]


def steps():
    gone, way, new = shown()
    return [
        step("A digit disappears", "A digit disappears",
             """We take a handwritten digit, and let it disappear in the fog. At first, there is only a little flicker. Then the lines become harder to see. In the end, there is nothing left but noise, like on an old television without a signal. In between, both are mixed: a certain share of picture, and a certain share of fog. We know exactly how much of each, because we have mixed them ourselves. That is the best thing about it. We can make as many practice exercises as we like, and we always know the right
             answer.""", dict(type="group", items=[heat(z) for z in gone]), "from a digit to pure noise"),
        step("Which part is fog", "Which part is fog?",
             """Now the exercise for the network. We show it a foggy picture, and tell it how thick the fog is. Then we ask: which part of this is fog? That is all! It does not have to paint anything, and it does not have to fool anybody. In training, the error falls steadily, from more than one to less than a fifth. No up and down, as in the duel. But whoever wants to recognise the fog has to know what digits look like, for everything else is fog. So by the way, the network learns what a digit
             is.""", bars([("at the beginning", 1.15, "bad", "1.15"), ("after the training", .18, "ok", "0.18")], w=280, title="the error"), "one simple question, and a calm training"),
        step("Out of the fog", "Out of the fog",
             """And now we turn the film round. We begin with pure noise, in which no digit has ever been hidden. We ask the network: which part is fog? It thinks that it recognises something, and we take a little away. Then we ask again. After twenty steps, there is a dark shadow. After thirty, you can guess the shape. After forty, there is a digit. Where did it come from? Nobody put it in. It is like looking at clouds for a long time, until you see a face in them. Only here, the cloud slowly becomes that
             face.""", dict(type="group", items=[heat(z) for z in way]), "it sees something in the noise, and it appears"),
        step("New digits", "All ten digits, and no copies",
             """We let it paint a thousand pictures. Sixty-one percent are clear, and the strict judge accepts them. All ten digits are among them. The rarest one comes forty-eight times, and the most frequent seventy-four times. So it does not have a favourite, as the forger did. And not a single one is a copy from the book. Do you remember the points on the spiral? There, the guess was perfect, and only copies came out. Here, a network has to guess. It is not perfect, and that is exactly why it invents something
             new.""", dict(type="group", items=[heat(z) for z in new]), "different, clear, and none of them copied"),
        step("How many steps", "How many steps are needed?",
             """Does it always have to be forty steps? We try it out. With one single step, nothing is clear, for the first guess is only a blurred average. With three steps, it is already sixty-one percent. More hardly helps with our tiny pictures. With large photos, it takes between twenty and fifty, and each one costs a full pass through a huge network. That is why such machines make you wait a few seconds. Many clever people work on getting by with fewer steps. In the next project, we find a surprisingly simple way to do
             that.""", bars([("1 step", 0, "bad", "0%"), ("3 steps", 61, "ok", "61%"), ("10 steps", 63, "ok", "63%"), ("40 steps", 61, "ok", "61%")], w=290, top=100, title="clear digits"), "more than one, but not always many"),
        step("Out of the fog", "What to remember",
             """To sum up. Mix pictures with fog, and ask a network which part is fog. To answer that, it has to understand what real pictures look like. After the training, you begin with pure noise, and take a little fog away at each step, until something clear is left. The training is calm, all kinds of pictures occur, and nothing is simply copied. The price is time, because it takes several steps. If you have ever asked a machine to paint you a picture, this is what happened. But must the way really be so
             long?""", flow(("pure noise", "bad"), ("take a little away", "hi"), ("a new digit", "ok"), box_w=160), "from the noise to the picture"),
    ]
