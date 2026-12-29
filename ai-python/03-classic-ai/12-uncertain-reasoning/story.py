"""The story of wet grass in the morning."""

from course import bars, flow, step

TITLE = "Uncertain Reasoning"
SUBTITLE = "The grass is wet in the morning. Did it rain, or was the sprinkler on? A look at the street helps."
ABOUT = """
Logic says yes or no. Life mostly says "probably". In the 1980s, Judea Pearl found a tidy way to reason with things that are only probable: draw what causes what, write down a few numbers, and let the calculation go in every direction.

Such a net can go from causes to effects, but also back from effects to causes, as a doctor does. It even shows something very human: when one cause has been found, the others become less likely.
"""
WORDS = [("Bayesian network", "a drawing of causes and effects, with a small table of chances for each of them"), ("evidence", "what has been seen"), ("inference", "working out how likely the rest is, given what was seen"), ("explaining away", "one cause is found, and so another becomes less likely"), ("rejection sampling", "make up many days, and keep only those that fit what was seen")]
CODE = ["Node", "Network"]
CASES = [("Time to ask, n things", "a net like a tree: O(n), with a cleverer method", "O(2ⁿ) here", "O(2ⁿ), and in general there is no quick way"), ("Numbers needed", "O(n) for few causes each", "far fewer than 2ⁿ", "2ⁿ if everything depends on everything"), ("Playing d days", "O(d · n)", "O(d · n)", "what was seen is rare: almost all days are thrown away")]
MISTAKES = [("Drawing the arrows from the effect to the cause", "Arrows go from the cause to the effect. The calculation then works in both directions."), ("Believing that wet grass and wet street say the same thing", "The street is wet only from rain. This difference is what makes it useful."), ("Leaving out a cause", "If nobody thought of the neighbour with a hose, the net will never suspect him")]
USE = ["Looking for the cause: medicine, machines, alarms", "Few examples, but good knowledge of how things are connected"]
AVOID = ["Pictures and texts, with thousands of values and no clear causes"]
EXERCISES = [("The grass is dry. How likely is rain?", "Ask `rain` with wet grass False: under 4%."), ("Which single look outside tells you the most about rain?", "The street. It hardly ever gets wet without rain."), ("Add a neighbour who sometimes washes a car in the street. What changes?", "Wet street gets one more cause, so it says less about rain.")]
SOURCES = ["Pearl, *Probabilistic Reasoning in Intelligent Systems*, 1988. The sprinkler is his well-known example; the numbers here are made up."]
HERO = 2


def net(marks=None):
    m = marks or {}
    return dict(type="chart", x=(0, 10), y=(0, 6), w=540, h=310, xticks=[], yticks=[], r=11, segments=[(6, 5, 2.6, 3.3, "muted", "head"), (6, 5, 4.6, 1.2, "muted", "head"), (6, 5, 8.2, 1.2, "muted", "head"), (2.3, 3, 4.1, 1.2, "muted", "head")],
                points=[(6, 5, m.get("r"), "rain"), (2.3, 3, m.get("s"), "sprinkler"), (4.4, .95, m.get("g"), "wet grass"), (8.4, .95, m.get("t"), "wet street")])


def pair(rain, sprinkler, title=None):
    return bars([("rain", rain, "cold", f"{rain}%"), ("sprinkler", sprinkler, "hi", f"{sprinkler}%")], w=340, top=100, title=title)


def steps():
    return [
        step("What causes what", "Wet grass in the morning",
             """You get up, and the grass in the garden is wet. Did it rain at night? Or was the sprinkler on? You were asleep, so you did not see it. Let us draw what causes what. Rain makes the grass wet, and it makes the street wet. The sprinkler makes the grass wet too, but not the street. And when it rains, the sprinkler almost never runs. These are four things with a few arrows. For each one, we write down how often it happens. It rains in two of ten nights, for example. More is not
             needed.""", net(), "the arrows go from the cause to the effect"),
        step("The grass is wet", "From the effect back to the cause",
             """Before you look outside, rain has a chance of twenty percent. Now you see the wet grass. How likely is rain now? The arrows go from the rain to the grass, but our thoughts go backwards. The computer imagines every possible night: with and without rain, with and without the sprinkler. It throws away all nights in which the grass stays dry. Among the others, it counts. The answer is thirty-eight percent for rain, and sixty-two for the sprinkler. So rain has become likelier,
             but the sprinkler is still the better guess.""", pair(38, 62, "the grass is wet"), "after a look at the grass"),
        step("A look at the street", "A look at the street",
             """Can you find out more without going to the neighbours? Yes, look at the street! The sprinkler does not reach it. If the street is wet as well, then it was rain, with ninety-two percent. If the street is dry, rain falls to three percent, and it was almost certainly the sprinkler. One single look has decided it. A good doctor works in the same way. Not every test is useful. The best one is the one that would look different for each of the possible causes.""",
             pair(92, 9, "the grass is wet, and the street too"), "one look, and it is nearly certain"),
        step("One cause explains the other away", "Case closed",
             """Now something very human. The grass is wet, so you suspect rain. Then your sister says: I forgot to turn off the sprinkler last night. What do you think about the rain now? You drop the idea at once. The computer does the same: rain falls from thirty-eight percent to less than one. But wait. The sprinkler does not stop the rain! It is only that the wet grass now has a good reason, and does not need another one. This is called explaining away. Logic with yes and no cannot do
             that. """, bars([("wet grass", 38, "cold", "rain 38%"), ("and the sprinkler was on", 0.7, "ok", "rain under 1%")], w=320, top=60), "one reason is enough"),
        step("From the cause to the effect", "It works in both directions",
             """The same drawing answers questions in the other direction. You hear on the radio that it will rain tonight. Should you put the shoes inside? The grass will be wet with ninety percent, and the street with ninety-five. So one small net can look forwards, from the cause to the effect, and backwards, from the effect to the cause. And it is small. For four things there are sixteen possible nights, but we needed only nine numbers. With forty things, that is the difference between a
             sheet of paper and a mountain.""", net({"r": "hi", "g": "ok", "t": "ok"}), "it rained: what else is true?"),
        step("Trying it out", "Or simply play it",
             """If the calculation gets too large, there is an old friend that helps: play it. Make up fifty thousand nights by throwing dice. Did it rain? Was the sprinkler on? Is the grass wet? Then keep only the nights with wet grass. That leaves about twenty-three thousand. In thirty-nine percent of them it rained. The exact answer was thirty-eight. Close enough! It only gets hard when you have seen something very rare. Then almost no made-up night fits, and you have to play for a very long
             time.""", flow("make up a night", ("does it fit?", "hi"), ("count the rain", "ok"), back="50,000 times"), "make up nights, and keep the ones that fit"),
        step("The grass is wet", "What to remember",
             """To sum up. Draw what causes what, and write down how likely each thing is, given its causes. Then you can ask in every direction: what will happen, and what was the reason? What you see changes how likely everything else is. The best question is the one whose answer differs for each cause. And when one cause is found, the others become less likely. With this project, the time of rules written by hand comes to an end. From now on, the computer learns from examples.""", net({"g": "hi", "r": "cold", "s": "cold"}), "from what you see to what you cannot see"),
    ]
