"""The story of two villages along a bent river."""

import numpy as np
from course import bars, flow, step
from sklearn.svm import SVC
from street import moons

TITLE = "Support Vector Machine with scikit-learn"
SUBTITLE = "The river is bent, and so must be the street. Nearness to a few important houses does the trick."
ABOUT = """
Lifting houses into a higher space is a lovely idea, but which new columns should you add? The kernel trick answers: none. You only need to know how near two houses are to each other. That is as if you had lifted them into a space with endlessly many dimensions, without ever going there.

Two settings decide everything: how far nearness reaches, and how much a wrong house costs. The library searches for both.
"""
WORDS = [("kernel", "a function that says how near two things are"), ("RBF", "the most common one: 1 for the same place, and quickly towards 0 with the distance"), ("gamma", "how quickly nearness fades"), ("C", "the price for a house on the wrong side"), ("kernel trick", "working in a very high space without ever calculating a single place in it")]
CODE = ["nearness", "by_hand", "search", "moons"]
CASES = [("Time to learn, n houses", "O(n²)", "between O(n²) and O(n³)", "O(n³)"), ("Time for one answer, v support vectors", "O(1): very few of them", "O(v)", "O(n): all houses are remembered"), ("Space", "O(v)", "O(v), and a cache while learning", "O(n)")]
MISTAKES = [("Leaving gamma to luck", "Search in steps of ten: 0.01, 0.1, 1, 10, 100"), ("A hundred thousand rows", "It takes for ever. Use `LinearSVC`, or boosting."), ("Forgetting to scale", "Nearness is a distance, so all columns need the same range")]
USE = ["A few hundred or thousand examples with bent borders"]
AVOID = ["Large tables", "When you want to explain the answer"]
EXERCISES = [("Gamma is 1, and two houses are 1 apart. How near are they?", "e⁻¹, which is about 0.37."), ("The model remembers all 200 of 200 houses. What does that tell you?", "It is learning by heart. Gamma is much too large."), ("How is this related to nearest neighbours?", "Here, too, near examples vote. But only the important ones, and each with its own weight.")]
SOURCES = ["Aizerman, Braverman and Rozonoer, 1964, had the idea of the kernel trick; Boser, Guyon and Vapnik, 1992, used it for this.", "The villages are made up."]
HERO = 0
X, Y = moons(200, 1)


def river(model=None, everything=True, title=""):
    p = dict(type="chart", x=(-1.7, 2.7), y=(-1.3, 1.7), xticks=[], yticks=[], r=4, points=[(float(a), float(b), "cold" if k == 0 else "hi") for (a, b), k in zip(X, Y, strict=True)], title=title)
    if model is not None:
        keep = set(model.support_.tolist())
        if not everything:
            p["points"] = [q for i, q in enumerate(p["points"]) if i in keep]
        xs, ys = np.linspace(-1.7, 2.7, 89), np.linspace(-1.3, 1.7, 121)
        values = model.decision_function(np.array([(x, y) for x in xs for y in ys])).reshape(89, 121)
        line = []
        for x, col in zip(xs, values, strict=True):
            cross = np.flatnonzero(np.sign(col[:-1]) != np.sign(col[1:]))
            if len(cross):
                i = int(cross[0]) if not line else int(min(cross, key=lambda c: abs(ys[c] - line[-1][1])))
                y = ys[i] + (ys[i + 1] - ys[i]) * abs(col[i]) / (abs(col[i]) + abs(col[i + 1]))
                line.append((round(float(x), 3), round(float(y), 3)))
        p["lines"] = [(line, "ok")]
    return p


def steps():
    bent = SVC(gamma=1.0).fit(X, Y)
    near = [(0, 1.0), (.25, .94), (.5, .78), (.75, .57), (1, .37), (1.5, .11), (2, .02), (3, 0)]
    wide = [(d, float(np.exp(-.1 * d * d))) for d in np.linspace(0, 3, 25)]
    tight = [(d, float(np.exp(-10 * d * d))) for d in np.linspace(0, 3, 61)]
    return [
        step("Two villages along a bent river", "The river is bent",
             """The road builder has a new job. This time, the two villages lie along a bent river, and they reach into each other, like two hands that want to shake. A straight street is right for ninety percent of the new houses. That sounds good, but every tenth family would be registered in the wrong village. A bent street gets ninety-seven percent. In the last story, we lifted the houses up to make a straight cut possible. But which height should we take here? Nobody
             knows.""", river(bent), "a bent street between two bent villages"),
        step("How near is near", "Ask only how near",
             """Here is the brilliant idea. We do not calculate any height at all. We only ask: how near is one house to another? The same place gets a one. Half a kilometre away, it is still zero point seven eight. One kilometre away, zero point three seven. And two kilometres away, almost nothing. So nearness fades, like the light of a lamp. A setting called gamma says how quickly. With a small gamma, the lamp shines across the whole country. With a large one, it only lights up its own front
             garden.""", dict(type="chart", x=(0, 3), y=(0, 1.05), xlabel="distance", ylabel="nearness", lines=[(wide, "cold", "small gamma"), (near, "ok", "middle"), (tight, "bad", "large")]), "nearness fades like the light of a lamp"),
        step("What the model remembers", "Lamps along the river",
             """Now the model puts a lamp on each important house. The houses of one village shine blue, and those of the other shine yellow. In a new place, we look at which colour is stronger. That is the whole calculation. And again, not every house is needed. Of two hundred houses, only thirty-seven get a lamp, and most of these stand along the river, where it matters. We have added up the light by hand, and the result is exactly the same as in the
             library.""", river(bent, everything=False), "37 of 200 houses get a lamp"),
        step("What the model remembers", "The kernel trick",
             """Why does this work? It can be proved that this nearness is the same as lifting all the houses into a space with endlessly many dimensions, and laying a straight street there. Nobody can calculate endlessly many numbers. But nobody has to! For the street, we only need to know how near the houses are to each other, and that is one small formula. This is called the kernel trick. It is like comparing two books by asking how much they have in common, without ever listing
             everything that is in them.""", flow(("two houses", "cold"), ("how near?", "hi"), ("one number", "ok"), box_w=160), "a huge space, and nobody has to go there"),
        step("Too stiff, too nervous", "How far should a lamp shine?",
             """Now everything depends on how far the lamps shine. If they shine too far, all the light mixes, and the street becomes almost straight. Eighty-six percent. If they shine only as far as the front garden, every house has its own little island of light. Then the known houses are one hundred percent right. But a new house stands in the dark, and it is right in only sixty-six percent of the cases. You also notice it because the model has to remember all two hundred houses. In between, it is ninety-seven
             percent.""", bars([("too far", 86, None, "86%"), ("just right", 97, "ok", "97%"), ("front garden only", 66, "bad", "66%")], w=300, top=100, title="new houses"), "learning by heart, in a new costume"),
        step("Let the library search", "Let the library search",
             """There are two settings: how far the lamps shine, and how strict we are. They depend on each other, so we must search for them together. We take four values for one, and five for the other, always in steps of ten. That makes twenty pairs, with five exams each. For two hundred houses, this takes a moment. For a hundred thousand, it would take days, because every house has to be compared with every other one. So this method is wonderful for small tables, and hopeless for giant
             ones.""", dict(type="grid", rows=[["", "", "", "", ""], ["", "", "1, 1", "", ""], ["", "", "", "", ""], ["", "", "", "", ""]], row_labels=["0.1", "1", "10", "100"], col_labels=["0.01", "0.1", "1", "10", "100"], cell_w=60, cell_h=42, marks={"1,2": "ok"}, title="strictness down, gamma across"), "twenty pairs, and the best one wins"),
        step("Two villages along a bent river", "What to remember",
             """To sum up. If the border is bent, do not search for clever new columns. Only ask how near things are to each other. The model puts lamps on a few important houses, and looks at whose light is stronger. That is the same as a straight street in an endlessly high space, without ever going there. How far the lamps shine decides between too stiff and too nervous, so search for it with exams. And remember: it is a fine tool for small tables, but far too slow for
             giant ones.""", river(bent), "nearness to a few important houses"),
    ]
