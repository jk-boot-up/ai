"""The story of the straight way."""

from functools import cache

import torch
from course import bars, flow, step
from straight import Judge, Painter, digits, learn, noise, seen, walk

TITLE = "Flow Matching"
SUBTITLE = "Why take detours? Draw a straight line from the noise to the picture, and learn only the direction."
ABOUT = """
Diffusion with its fog levels and shares is quite complicated. There is a simpler way, and it is even better: straight lines.

The network learns to answer only one question: I am here, so in which direction do I have to go? Most new painting machines work like this.
"""
WORDS = [("flow matching", "learning the direction from the noise to the picture"), ("velocity", "the direction, and how fast"), ("rectified flow", "ways that have been made straight"), ("reflow", "learning once more from your own ways"), ("Euler step", "ask for the direction, take a step, and ask again")]
CODE = ["Painter", "learn", "walk", "detour", "again"]
CASES = [("Time for one picture, k steps, w weights", "O(w), with straight ways", "O(k · w)", "O(k · w)"), ("Space", "O(w)", "O(w)", "O(w)"), ("Clear pictures", "a few steps: most", "one step after straightening: many", "one step before that: none")]
MISTAKES = [("Expecting the error to go down to zero", "At every place, many lines cross. Nobody can know which one is meant."), ("Giant steps on a curved way", "You leave the way. Take more steps, or straighten it."), ("Straightening from a bad network", "It learns from its own pictures, and so from its own mistakes")]
USE = ["As the first choice for new picture, sound and video models"]
AVOID = ["Nothing speaks against it. If a good diffusion model already exists, you can keep it."]
EXERCISES = [("A line goes from -1 to 3. Where are you after a quarter of the way, and what is the direction?", "At 0, and the direction is +4."), ("The way is 1.00 times as long as a straight line. How many steps are needed?", "One, in theory."), ("Why can you walk back from a digit to its noise?", "Nothing is random on the way. At every place, there is exactly one direction.")]
SOURCES = ["Lipman and others, *Flow Matching for Generative Modeling*, 2023; Liu, Gong and Liu, *Flow Straight and Fast*, 2023. The digits come with scikit-learn."]
HERO = 1


def heat(x, title=None, cell=17):
    """An 8 by 8 picture as grey squares."""
    d = dict(type="heat", rows=[[round(min(max(float(v), 0), 1), 2) for v in row] for row in x.reshape(8, 8)], cell=cell, text=False, top=1.0)
    return d | ({"title": title} if title else {})


@cache
def shown():
    torch.set_num_threads(1)
    x, y, _, _ = digits()
    net = Painter()
    learn(net, x, 150)
    way = walk(net, noise(200), 30)
    i = Judge(x, y).sees(seen(way[-1]))[0].nonzero()[0, 0]
    return [seen(way[k][i]) for k in (0, 12, 21, 30)]


def steps():
    way = shown()
    return [
        step("Only the direction", "Why take detours?",
             """The way through the fog works well, but it is rather roundabout. There are shares, and levels, and at each step, fog is taken away and some of it put back. Then somebody asked a wonderfully naive question. Why don't we simply go straight? On one side, there is noise. On the other side, there is a picture. Between two points, you can always draw a straight line. If you walk along it, the noise slowly turns into the picture. All you need to know is: in which
             direction?""", dict(type="chart", x=(0, 4), y=(0, 3), w=330, h=190, xticks=[], yticks=[], segments=[(.6, .6, 3.4, 2.4, "ok")], points=[(.6, .6, "bad", "noise"), (3.4, 2.4, "ok", "picture"), (2, 1.5, "hi", "in which direction?")]), "simply go straight"),
        step("Only the direction", "Stand on the line, and ask",
             """The training could hardly be simpler. Take some noise, and take a real digit. Draw the line between them, and stand anywhere on it. Now ask the network: where does it go from here? The right answer is the picture minus the noise, and that is a plain subtraction. The error falls from one point eight to about a half, and stays there. That is no failure. At every place, many lines cross, one going to a three, and another one to an eight. The network cannot know which is meant. So it learns the average direction, and that is exactly what we
             need.""", dict(type="chart", x=(0, 4), y=(0, 3), w=330, h=190, xticks=[], yticks=[], segments=[(.4, .5, 3.6, 2.6, "cold"), (.4, 2.5, 3.6, .5, "cold"), (.4, 1.4, 3.6, 1.7, "cold")], points=[(2, 1.53, "hi", "many lines cross here"), (3.6, 2.6, "ok", ""), (3.6, .5, "ok", ""), (3.6, 1.7, "ok", "")]), "the average of all directions"),
        step("On the way", "On the way",
             """Now we go. We begin with noise, and ask for the direction. We take a small step, and ask again. After a third of the way, it is still flickering. After two thirds, a digit shows through. At the end, it is there. It feels like the way through the fog, but it is simpler. We never put any fog back, and never throw any dice on the way. Everything is decided by the noise at the beginning. If you start twice with the same noise, you get the same digit twice. And if you change it a little, the digit changes a
             little.""", dict(type="group", items=[heat(z) for z in way]), "ask for the direction, and take a step"),
        step("How many steps", "How many steps?",
             """How often do we have to ask? With one single giant step, nothing comes out, zero percent. But with only two steps, it is seventy-five percent! With ten, it is eighty-two. The way through the fog reached about sixty, with the same digits and an equally large network. So it is not only simpler, but better as well. The reason is that the ways are nearly straight. On average, they are only six percent longer than a straight line. On a nearly straight road, you can take long steps, without getting off
             it.""", bars([("1 step", 0, "bad", "0%"), ("2 steps", 75, "ok", "75%"), ("5 steps", 80, "ok", "80%"), ("10 steps", 82, "ok", "82%")], w=290, top=100, title="clear digits"), "two steps are nearly enough"),
        step("Make the way straight", "Make the way even straighter",
             """Can we do it in one step? The ways still have small bends, because so many lines crossed in the training. Here is a clever trick. We let the finished network walk four thousand times, and write down where it started, and where it arrived. Then it learns once more, with exactly these pairs. Now no lines cross any more, and the ways become perfectly straight. And with one single step, sixty-four percent are clear, in place of none! It costs a little quality, though, because it learns from its own pictures, with all their
             mistakes.""", bars([("one step, before", 0, "bad", "0%"), ("one step, after", 64, "ok", "64%"), ("many steps, before", 81, "hi", "81%")], w=280, top=100, title="clear digits"), "on a straight road, one step is enough"),
        step("There and back", "There and back",
             """Because nothing is random on the way, you can also walk it backwards. We take a finished digit, and go back step by step, until only noise is left. And it is the very same noise that we started with! So every digit has its own noise, and every noise has its own digit. That is useful. If you want to change a real photo, you first walk back to its noise. Then you set off again, with a slightly different wish. The picture stays nearly the same, and only the hair has suddenly become
             red.""", flow(("the noise", "cold"), ("a digit", "ok"), back="and back to the same noise", box_w=150), "every picture has its own noise"),
        step("Only the direction", "What to remember",
             """To sum up. Draw a straight line from the noise to a picture, stand on it, and learn the direction. To paint, begin with noise, ask for the direction, take a step, and ask again. That is simpler than the fog, and a few steps are enough. If you learn once more from your own ways, they become so straight that a single step will do. And you can walk back, too. That is why most new painting machines do it like this. But so far, they paint whatever they like. How do you tell them what you would like to
             have?""", flow(("noise", "bad"), ("which direction?", "hi"), ("a picture", "ok"), box_w=150), "the straight way is the best"),
    ]
