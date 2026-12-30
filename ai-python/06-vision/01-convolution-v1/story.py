"""The story of a small window that slides over the photo of a palace."""

import numpy as np
from course import flow, step
from window import BLUR, UPRIGHT, edges, photo, slide, strongest

TITLE = "Convolution"
SUBTITLE = "A small window slides over a photo and asks the same question everywhere: is there an edge here?"
ABOUT = """
For a computer, a photo is only a large table of numbers. How can it find an eye, a wheel or an edge in it?

With a tiny window that slides over the photo. At every place it multiplies, adds up, and moves on. This one idea is behind face recognition, X-ray diagnosis and self-driving cars.
"""
WORDS = [("pixel", "one point of a photo, as a number for its brightness"), ("kernel, or filter", "the small window with its weights"), ("feature map", "all answers of a window, again as a picture"), ("stride", "how far the window moves in each step"), ("padding", "a border of zeros, so that the result stays as large as the photo"), ("pooling", "making it smaller, by keeping only the strongest answer")]
CODE = ["slide", "edges", "strongest", "find"]
CASES = [("Time, photo with n points, window with k", "O(n · k)", "O(n · k)", "O(n · k)"), ("With large steps s", "O(n · k / s²)", "O(n · k / s²)", "O(n · k)"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "In mathematics, a convolution turns the window upside down first. In deep learning, nobody does, because the weights are learned anyway."
MISTAKES = [("The result is smaller than expected", "A window of 3 has no place at the border. Add a border of one."), ("The numbers suddenly go below zero", "That is right: dark to bright and bright to dark have opposite signs"), ("Searching for a pattern without taking the average away", "Then bright places always win")]
USE = ["Photos, sounds, and everything in which neighbours belong together"]
AVOID = ["Tables in which the order of the columns means nothing"]
EXERCISES = [("A photo has 100 by 100 points, and the window is 5 by 5. How large is the result?", "96 by 96."), ("What does a window do that has a 1 in the middle and zeros around it?", "Nothing: the photo stays as it is."), ("How do you find edges that run at an angle?", "Take both windows, and combine their answers as in Pythagoras. That is what `edges` does.")]
SOURCES = ["The photo \"China\" is by the user ultraorange_raf, licence CC BY 2.0, and comes with scikit-learn.", "Sobel and Feldman, 1968, for the window that finds edges; Fukushima, *Neocognitron*, 1980."]
HERO = 5


def heat(p, cell=7):
    lo, hi = float(p.min()), float(p.max())
    return dict(type="heat", rows=[[round((float(v) - lo) / (hi - lo + 1e-9), 2) for v in r] for r in p], cell=cell, cell_h=cell, top=1, text=False)


SMALL = photo(16)
WALL = np.array([[0, 0, 1, 1, 1]] * 4, float)


def table(p, marks=None, w=42):
    return dict(type="grid", rows=[[f"{v:g}" for v in r] for r in p], cell_w=w, cell_h=w, marks=marks or {})


def steps():
    noisy = photo(16) + np.random.default_rng(0).normal(0, .12, SMALL.shape)
    return [
        step("A photo is a table", "What the computer sees",
             """You see a palace, with roofs, trees and a sky above. What does a computer see? Only numbers. Every point of the photo has one: zero is black, one is white, and everything in between is grey. A photo is nothing but a large table. If you make it a bit smaller, there are fifty-three rows and eighty columns, more than four thousand numbers. Nowhere does it say: here is a roof. So how do you find something in such a table?""",
             heat(SMALL, 10), "a palace, as a table of numbers"),
        step("One place of the window", "The small window",
             """Take a small window, three by three points large. In it are nine weights: minus on the left, zero in the middle, and plus on the right. Put it on a place of the photo. Now multiply each point by the weight that lies on it, and add everything up. If it is dark on the left and bright on the right, you get four, a loud answer. If it is equally bright everywhere, minus and plus cancel out, and the answer is zero. So this window asks a question: does it get brighter here from left to
             right?""", dict(type="group", items=[table(UPRIGHT), table(np.ones((3, 3)) * [[0, 0, 1]])]), "the window on the left, a piece of a photo on the right"),
        step("Slide over the wall", "Slide it over the photo",
             """Now the window slides. First along the top row, one step at a time, then one row further down, as if you were reading a page. At every place it asks the same question, and we write down the answer. So a new picture is made out of the answers. Our photo is a wall that is dark on the left and bright on the right. The answers are: four, four, zero. Loud at the edge, and silent on the plain wall. The wonderful thing is that nine weights are enough for the whole photo, no matter how large it
             is.""", dict(type="group", items=[table(WALL), table(slide(WALL, UPRIGHT), {f"{r},{c}": "ok" for r in range(2) for c in range(2)})]), "the photo, and the answers of the window"),
        step("Different windows, different questions", "Other windows, other questions",
             """If you change the weights, the window asks something else. If all nine are the same, it takes the average of the neighbours. That makes the picture softer, and noise almost halves, from zero point zero eight to zero point zero four five. The other window, turned on its side, finds lying edges. In our palace there are more of those than upright ones, because it has so many wide roofs. The photo editor on your phone works like that, too. Every time you make a picture softer or sharper, a small window slides over
             it.""", dict(type="group", items=[heat(noisy, 7), heat(slide(noisy, BLUR), 7)]), "with noise, and after the average window"),
        step("Different windows, different questions", "The edges of the palace",
             """Now let us take the upright and the lying window together, and combine their answers. What comes out is a drawing of all the edges. The sky is almost silent, because nothing changes there. But in the palace, the edges are five times as strong. Look at what has happened: a table of brightness has become a table of shapes. It no longer matters whether the photo was taken in the sun or in the shade. That is just what a computer needs, if it should recognise things later
             on.""", dict(type="group", items=[heat(SMALL, 7), heat(edges(photo(16)), 7)]), "brightness becomes shape"),
        step("Keep only the strongest", "Keep only the strongest",
             """The answers can be made smaller without losing much. We take little squares of two by two, and keep only the largest number in each of them. Fifty-one rows become twenty-five, and then twelve. The exact place gets a little blurred, but the important thing stays: here was an edge. That saves work, and it has another advantage. If the palace moves one point to the side, hardly anything changes in the small picture. And we do not want to be confused by such trifles.""",
             dict(type="group", items=[heat(edges(photo(16)), 8), heat(strongest(edges(photo(16))), 8)]), "smaller, but the edges are still there"),
        step("Find a piece of the photo", "Find a piece of the photo",
             """A window can also look for something quite particular. We cut a small piece out of the photo, and use the piece itself as the window. It slides over the whole photo, and answers loudest where everything fits. We even add noise to the photo first. Still, it finds exactly the right place: row thirty, column forty. So a window can find edges, but also a corner, an eye or a wheel. You only need the right weights. And who sets them? You can guess it already: they can be
             learned.""", flow(("a small piece", "cold"), ("slides over everything", "hi"), ("loudest here", "ok"), box_w=170), "the window answers loudest where it fits"),
        step("Slide over the wall", "What to remember",
             """To sum up. A photo is a table of numbers. A small window slides over it, multiplies, adds up, and asks the same question everywhere. The answers form a new picture. Depending on the weights, the window finds edges, makes things softer, or searches for a certain pattern. With a border of zeros, the size stays the same. With larger steps, or by keeping only the strongest, it gets smaller. And because the same few weights are used everywhere, it does not matter where in the photo something
             is.""", dict(type="group", items=[heat(SMALL, 6), heat(edges(photo(16)), 6)]), "the same question at every place"),
    ]
