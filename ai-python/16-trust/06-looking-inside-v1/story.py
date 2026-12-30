"""The story of a single unit, and what it is there for."""

from course import bars, flow, step

TITLE = "Looking Inside"
SUBTITLE = "A network is not a locked safe. You can open it, and ask a single unit: when do you call, what do you look at, and what would happen without you?"
ABOUT = """
We know every number in a network, and still, we often do not know why it does something. But we can examine it, as a doctor examines a patient.

Here, you open a small network that reads handwritten digits. You look for a unit with a clear task, draw what it looks at, switch it off, and turn a knob until a one becomes a seven.
"""
WORDS = [("interpretability", "finding out how a model works inside"), ("neuron", "a single unit that calls more or less loudly"), ("ablation", "switching something off, and seeing what is missing"), ("probe", "checking whether something can be read off the units"), ("steering", "pushing the units in one direction, and so changing the answer")]
CODE = ["Net", "Net.units", "Net.points", "loudest", "specialist", "hidden_share", "probe", "push", "draw"]
CASES = [("Time to ask u units about n pictures", "O(n · u)", "the same", "the same"), ("Time to switch each unit off once", "O(u · n · w)", "O(u · n · w)", "O(u · n · w)"), ("Space", "O(n · u)", "O(n · u)", "O(n · u)")]
NOTE = "In a network with 24 units, you can look at each one. Large models have millions, and most units there take part in many things at once. That is why people look for directions in place of single units."
MISTAKES = [("Giving a unit a name after three pictures", "Look at many, and also at those for which it stays silent"), ("Believing that what can be read off is also used", "It may be there, without the network doing anything with it. Only switching off or pushing shows that."), ("Forgetting to compare", "Much can already be read off a network that has learned nothing at all")]
USE = ["For finding mistakes, for safety, and out of curiosity"]
AVOID = ["If you only want to know whether a model is good: then an exam is enough"]
EXERCISES = [("Of the 50 loudest pictures of a unit, 49 show a three. How many percent is that?", "98."), ("Why is the comparison with an untrained network so important?", "It shows how much was already contained in the pictures themselves."), ("Why does the eight suffer if a unit for the three is switched off?", "Both share the same curves on the right. The unit helps with both.")]
SOURCES = ["Alain and Bengio, *Understanding Intermediate Layers Using Linear Classifier Probes*, 2016; Olah and others, *Zoom In: An Introduction to Circuits*, 2020."]
HERO = 3


def steps():
    return [
        step("A closed box", "A closed box?",
             """People often say that a neural network is a closed box, and nobody knows what happens in it. That is only half true. We know every single number. Our small network has about eighteen hundred of them, and it reads ninety-seven percent of the handwritten digits correctly. The numbers are not secret. They just do not tell us anything, like a letter in a foreign language. So we do what a doctor does. We listen, take a picture, and press somewhere to see what happens. In the middle of the network, there are twenty-four units. Let us get to know one of
             them.""", flow(("64 dots", "cold"), ("24 units", "hi"), ("10 digits", "ok"), box_w=140), "we know every number, but not what it means"),
        step("When does it call", "When does it call?",
             """Each unit calls more or less loudly for every picture. So we show the network all the digits, and take the fifty pictures for which one unit calls the loudest. What do they have in common? Ninety-eight percent of them show a three! It looks as if we had found the unit for the three. Lovely, but let us not be too quick. We look at another one, and its fifty loudest pictures show five different digits. Most units are like that. They do not have one single task, but help a little in several places, as in a small company where everybody does
             everything.""", bars([("shows a three", 98, "ok", "98%"), ("something else", 2, "dim", "2%")], w=280, top=100, title="the 50 loudest pictures of one unit"), "one has a clear task, others do a bit of everything"),
        step("What does it look at", "What does it look at?",
             """Now we want to know what this unit looks for. It is connected to each of the sixty-four dots. Some connections are positive: if it is dark here, I call louder. Others are negative: if it is dark here, I keep quiet. We draw both, each one in its own place. At the top, there is a curve. On the right, it goes on downwards. On the left, where a three is open, it does not want to see anything. Nobody has told it what a three looks like. It has found out for itself what to look for, and also what must not be
             there.""", dict(type="grid", rows=[list(r.replace(".", " ")) for r in ("....##..", "..#..#..", ".#--#...", "..-##--.", ".--##.-.", "..-..#..", ".....##.", "........")], cell_w=30, cell_h=26, marks={f"{r},{c}": ("ok" if v == "#" else "bad") for r, row in enumerate(("....##..", "..#..#..", ".#--#...", "..-##--.", ".--##.-.", "..-..#..", ".....##.", "........")) for c, v in enumerate(row) if v != "."}), "green: it wants to see something here, red: it does not"),
        step("Switch it off", "Switch it off",
             """So is this really the unit for the three? We put it to the test, and switch it off. All the other units stay as they are. Overall, the network drops from ninety-seven to eighty-nine percent. And which digit suffers the most? Not the three, but the eight! Forty percent of the eights are no longer recognised. We would never have guessed that. But if you think about it, it makes sense. An eight is a three that has been closed on the left. Both share the same curves. So what a unit calls for, and what it is needed for, are two different
             things.""", bars([("all digits, before", 97, "ok", "97%"), ("all digits, without it", 89, "hi", "89%"), ("eights that are lost", 40, "bad", "40%")], w=250, top=100), "it calls for the three, but the eight needs it"),
        step("What it knows without being asked", "What it knows without being asked",
             """Can the network do more than it was taught? We ask whether a digit is even or odd. Nobody has ever told it anything about that. But from the calls of its units, it can be read off with a simple straight line, and that is right in ninety-two percent of all cases. Impressive! Or is it? A good doctor compares with a healthy person. We take a network that has learned nothing at all, and do the same. Eighty-eight percent! So most of it was already in the pictures, and the learning only added a little. Without this comparison, we would have fooled
             ourselves.""", bars([("trained", 92, "ok", "92%"), ("learned nothing", 88, "cold", "88%")], w=280, top=100, title="even or odd, read off the units"), "always compare with one that knows nothing"),
        step("Turn the knob", "Turn the knob",
             """Finally, we do not only want to watch, but to take part. We show the network many ones. While it is calculating, we push its units a little in the direction of the seven. The picture stays the same. Without a push, it says one, every time. With a small push, it wavers. With a stronger one, eighty percent are a seven for it, and then all of them. So we have found a knob with a meaning. The same is done with large language models. There are directions in them for politeness, or for a certain topic, and you can turn them up or
             down.""", dict(type="grid", rows=[["100%", "0%"], ["37%", "27%"], ["0%", "80%"], ["0%", "100%"]], row_labels=["no push", "a small one", "a stronger one", "a strong one"], col_labels=["says one", "says seven"], cell_w=110, marks={"0,0": "ok", "1,0": "hi", "1,1": "hi", "2,1": "bad", "3,1": "bad"}), "the picture stays, and the answer changes"),
        step("Switch it off", "What to remember",
             """To sum up. A network can be examined. See when a unit calls, and draw what it looks at. Then switch it off, because only that shows what it is needed for. Something may be readable without being used, so compare with a network that has learned nothing. And with a push in the right direction, you can change the answer. In large models, a single unit usually has many tasks at once, and that makes it difficult. There is a way of untangling them, and in the next version, we train a small helper that does exactly
             that.""", flow(("listen", "cold"), ("switch off", "hi"), ("push", "ok"), box_w=130), "examine it like a doctor"),
    ]
