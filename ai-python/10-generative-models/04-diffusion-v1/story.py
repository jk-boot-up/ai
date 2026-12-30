"""The story of points that find their way out of the fog."""

import numpy as np
from course import bars, flow, step
from fog import clear_up, fog, spiral

TITLE = "Diffusion"
SUBTITLE = "Making something unclear is easy. But if you can take away a little fog at a time, a picture appears from nothing."
ABOUT = """
The best painting machines of today do not begin with an empty page. They begin with pure noise, and take a little of it away, again and again, until a picture is left.

Here, you see the whole idea without any network: with points on a sheet of paper, and with an answer that we can calculate exactly.
"""
WORDS = [("diffusion", "slowly dissolving something in noise, and going back"), ("noise level", "how thick the fog is"), ("denoiser", "guesses what is behind the fog"), ("reverse process", "the way back, from the noise to the picture"), ("sampling step", "guess, and go a part of the way")]
CODE = ["fog", "guess", "levels", "clear_up", "distance"]
CASES = [("Time for one step, n known points", "O(n)", "O(n)", "O(n) for each new point"), ("Time for a new point, k steps", "O(k · n)", "O(k · n)", "O(k · n)"), ("Space", "O(n)", "O(n)", "O(n)")]
MISTAKES = [("Going all the way to the first guess", "In thick fog, the guess is only the average of everything. Go a part of the way, and guess again."), ("Equal steps from thick to thin", "Most happens in thin fog. Make each level thinner by the same factor."), ("Believing that a perfect guess is the goal", "Then only copies come out. A network that has to generalise invents something new.")]
USE = ["To understand painting machines, before a network comes into it"]
AVOID = ["Real pictures: there, nobody can calculate the guess, and a network has to learn it"]
EXERCISES = [("There are two known points, at 0 and at 2, and the foggy point is at 1. Where did it come from?", "The best guess is 1: both are equally likely."), ("The fog is halved at each of 3 steps, starting at 4. How thick is it afterwards?", "0.5."), ("Why does the guess in thick fog point to the middle?", "It could have come from anywhere, so the average is the best answer.")]
SOURCES = ["Sohl-Dickstein and others, *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*, 2015; Karras and others, *Elucidating the Design Space of Diffusion-Based Generative Models*, 2022."]
HERO = 4


def cloud(p, mark="hi", reach=1.9, r=2.5):
    return dict(type="chart", x=(-reach, reach), y=(-reach, reach), w=165, h=165, xticks=[], yticks=[], r=r,
                points=[(round(float(a), 2), round(float(b), 2), mark, "") for a, b in p if abs(a) < reach and abs(b) < reach])


def steps():
    x, r = spiral(), np.random.default_rng(1)
    way = clear_up(3.0 * np.random.default_rng(2).normal(size=(300, 2)), x, 40)
    return [
        step("A pattern", "Something with a shape",
             """Take two hundred points on a sheet of paper. They lie on a spiral, like the shell of a snail. This is our picture. We want a machine that makes new points which also lie on this spiral. But the machine does not know the word spiral. It only knows the points. In a real painting machine, each point would be a whole photo, and the spiral would be everything that looks like a photo. On paper, we can watch what happens there. And you will not need more than a pencil to understand
             it.""", cloud(x, "ok"), "new points should lie on the spiral, too"),
        step("Into the fog", "Into the fog",
             """We begin with the opposite. We push every point a little, in a random direction. With a little fog, you can still recognise the spiral. With more, it gets blurred. With very much fog, only a big cloud is left, and nobody could say what was there before. Destroying is easy! Anybody can do it, without having learned anything. It is like a drop of ink in a glass of water. It spreads, until everything is evenly grey. And now comes the crazy question. Can we go backwards? Can the drop come together
             again?""", dict(type="group", items=[cloud(fog(x, .05, r), "ok"), cloud(fog(x, .3, r), "hi"), cloud(fog(x, 3, r), "bad", 6)]), "getting into the fog is easy"),
        step("Where did it come from", "Where did it come from?",
             """The way back begins with a small question. Here is a point in the fog. Where did it probably come from? If the fog is thin, it must have been close by, and we can say it fairly exactly. If the fog is thick, it could have come from anywhere. Then the best answer is somewhere in the middle of all points. We can calculate that. Every known point gets a weight, and the easier it could have landed here, the more it counts. Then we take the average. No network is needed for this, only
             patience.""", dict(type="grid", rows=[["somewhere in the middle"], ["roughly over there"], ["right next door"]], row_labels=["thick fog", "medium", "thin fog"], cell_w=200, marks={"0,0": "bad", "1,0": "hi", "2,0": "ok"}), "the thinner the fog, the better the guess"),
        step("In one go, or little by little", "Not in one go",
             """So let us begin with pure fog, guess, and go straight there. What happens? Almost all the points land in the same few places in the middle. Only thirteen of two hundred places are reached. Of course: in thick fog, the guess is only the average of everything. The trick is not to trust the first guess too much. You go only a part of the way. There, the fog is already a little thinner, and the view is better. You guess again, and go on. With forty such steps, the points are spread over one hundred and fifty-three
             places.""", bars([("1 step", 13, "bad", "13"), ("3 steps", 48, "hi", "48"), ("8 steps", 139, "ok", "139"), ("40 steps", 153, "ok", "153")], w=290, top=200, title="how many of 200 places are reached"), "guess, go a little way, and guess again"),
        step("Out of the fog", "Out of the fog",
             """Now watch what happens on the way. At first, there is only a big cloud without any order. After twenty of forty steps, the points gather. After thirty, there is a spiral in the haze. In the end, it is clear and sharp, as if it had always been there! We began with pure chance, and pure chance has become a pattern. Each point only took small steps, and each one only asked: where did I probably come from? But where it lands was decided by the chance at the start. That is why something else comes out each
             time.""", dict(type="group", items=[cloud(way[0], "bad", 6), cloud(way[20], "hi"), cloud(way[40], "ok")]), "order comes out of pure chance"),
        step("Too perfect", "Too perfect",
             """There is a catch, though. We look closely, and find that ninety-five percent of the new points lie exactly on a known one. We have not invented anything new, only copied! Why? Our guess is perfect. It knows all two hundred points by heart, and always leads back to one of them. A real painting machine does not calculate this guess. A network has to learn it, and it cannot remember everything exactly. It understands roughly how things go. And this little bit of inaccuracy is the very reason why it can create something
             new.""", bars([("exact copies", 95, "bad", "95%"), ("new points", 5, "ok", "5%")], w=290, top=100, title="with a perfect guess"), "only somebody imperfect invents new things"),
        step("In one go, or little by little", "What to remember",
             """To sum up. It is easy to dissolve a picture in fog. The way back goes little by little. At each step, you guess what is behind the fog, go only a part of the way there, and guess again. The thinner the fog, the better the guess. In this way, order comes out of pure chance. If the guess is perfect, only copies come out. So in the next project, a network has to learn to guess, and in place of points on paper, there will be handwritten digits, which appear from the
             noise.""", flow(("guess", "hi"), ("go a little way", "cold"), ("less fog", "ok"), back="until it is clear", box_w=150), "a little less fog each time"),
    ]
