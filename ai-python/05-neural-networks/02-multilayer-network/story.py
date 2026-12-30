"""The story of a light with two switches and three neurons."""

import numpy as np
from course import flow, step
from demo import water
from network import imitate

TITLE = "Multilayer Network"
SUBTITLE = "One neuron cannot understand a light with two switches. Three neurons in two layers can."
ABOUT = """
A single neuron draws one straight line. If the outputs of some neurons are the inputs of others, the network can draw any shape at all.

Two things are needed for that: a layer in the middle, and a bend after each layer. Without the bend, a hundred layers are no better than one. This project builds such networks by hand, so that you see that there is no magic inside.
"""
WORDS = [("layer", "neurons side by side that all see the same numbers"), ("hidden layer", "a layer between the inputs and the answer"), ("activation, or bend", "a simple function after each neuron, such as: below zero becomes zero"), ("relu", "the most common bend: max(0, x)"), ("parameter", "a weight or a bias"), ("universal approximation", "with enough hidden neurons, a network can follow any smooth curve")]
CODE = ["Layer", "Network", "one_but_not_both", "imitate"]
CASES = [("Time for one answer, layers of width w", "O(w²) for each layer", "O(w²) for each layer", "O(w²) for each layer"), ("Space", "O(w²) for each layer", "the same", "the same"), ("Neurons to follow a curve", "straight: one", "smooth: a few dozen", "many inputs: the number can explode")]
MISTAKES = [("Leaving out the bend", "Then all layers together are only one straight line"), ("Bending the last layer when any number is allowed as an answer", "Leave the last one as it is, or it can never say less than zero"), ("Mixing up rows and columns", "Here, a row is an example, and a column of the weights is a neuron")]
USE = ["When straight lines are not enough"]
AVOID = ["When a line does the job: it can be explained, and a network cannot"]
EXERCISES = [("How many weights and biases does a network with 64 inputs, 128 hidden neurons and 10 answers have?", "64·128 + 128 + 128·10 + 10 = 9,610."), ("Which bend is used in the light?", "The step: 1 above zero, otherwise 0."), ("Three layers without a bend. Which single layer does the same?", "The one whose weights are the product of the three tables.")]
SOURCES = ["Cybenko, 1989; Hornik, Stinchcombe and White, *Multilayer Feedforward Networks are Universal Approximators*, 1989."]
HERO = 1


def light():
    return dict(type="tree", nodes=[("o", "the first, but not the other", "ok"), ("a", "at least one up?", "hi"), ("b", "both up?", "hi"), ("a1", "left", "cold"), ("a2", "right", "cold"), ("b1", "left", "cold"), ("b2", "right", "cold")], edges=[("o", "a", "+1"), ("o", "b", "-2"), ("a", "a1"), ("a", "a2"), ("b", "b1"), ("b", "b2")])


def curve(steps_):
    t = np.linspace(0, .999, 160)
    n = imitate(water, steps_)
    return dict(type="chart", x=(0, 1), y=(0, 1), w=300, h=190, xticks=[], yticks=[], title=f"{2 * steps_} neurons", lines=[([(float(a), float(b)) for a, b in zip(t, water(t), strict=True)], "cold"), ([(float(a), float(b)) for a, b in zip(t, n(t[:, None]).ravel(), strict=True)], "hi")])


def steps():
    return [
        step("A light with two switches", "A light with two switches",
             """On a staircase, there is a light with two switches, one at the bottom and one at the top. If both point down, it is dark. If you push one up, the light goes on. If you push the other one up as well, it goes off again. So the light is on when exactly one of them is up. Every child understands that after two minutes. But a single neuron cannot learn it, no matter how long you train it. It can only draw one straight line. What if we take several
             neurons?""", dict(type="grid", rows=[["down", "down", "off"], ["down", "up", "on"], ["up", "down", "on"], ["up", "up", "off"]], col_labels=["below", "above", "the light"], cell_w=96, marks={"0,2": "bad", "1,2": "ok", "2,2": "ok", "3,2": "bad"}), "exactly one must be up"),
        step("Three neurons", "Three neurons are enough",
             """We take three. The first one asks: is at least one switch up? That is easy, a line can do that. The other one asks: are both up? That is easy, too. These two do not talk to the lamp. They pass their answers on to a third neuron. And it says: light on if the first one says yes, but the other one says no. So we have cut a hard question into three easy ones. That is the whole secret of networks. Each neuron does something simple, and builds on what others have already found
             out.""", light(), "one hard question becomes three easy ones"),
        step("A new view", "The world seen anew",
             """You can look at it in another way. The two neurons in the middle give the switches a new description. Before, there were four positions of the switches. After the first layer, only three points are left, because the two cases with a single switch up have fallen onto the same spot. And now a straight line can separate them! The middle layer has not solved the puzzle. It has described it in such a way that it becomes easy. Neural networks do exactly that, layer by layer.""",
             dict(type="group", items=[dict(type="chart", x=(-.4, 1.4), y=(-.4, 1.4), w=210, h=210, xticks=[], yticks=[], r=10, title="before", points=[(0, 0, "bad"), (0, 1, "ok"), (1, 0, "ok"), (1, 1, "bad")]), dict(type="chart", x=(-.4, 1.4), y=(-.4, 1.4), w=210, h=210, xticks=[], yticks=[], r=10, title="after the middle layer", points=[(0, 0, "bad"), (1, 0, "ok"), (1, 1, "bad")], lines=[([(.25, -.35), (1.35, .75)], "cold")])]), "now a straight line is enough"),
        step("Without a bend", "The little bend",
             """There is a small detail that everything depends on. After adding up, each neuron bends its result. The most popular bend is very simple: whatever is below zero becomes zero, and everything else stays. Why is that needed? Without the bend, each layer is only stretching and turning. And two turns, one after the other, are again just one turn. You could stack a hundred layers, and it would still be only a straight line. Only the bend makes the layers worth their
             while.""", dict(type="chart", x=(-3, 3), y=(-1, 3), xlabel="goes in", ylabel="comes out", lines=[([(-3, 0), (0, 0), (3, 3)], "ok", "with a bend"), ([(-1, -1), (3, 3)], "dim")]), "below zero becomes zero"),
        step("Imitate any curve", "It can follow any curve",
             """How much can such a network do? Take the tide at the sea, which rises and falls in the course of a day. Two neurons with a bend together make one step of a staircase. With eight neurons, we get a rough staircase that roughly follows the tide. With thirty-two, you can already recognise the curve. With one hundred and twenty-eight, you hardly see a difference. So with enough neurons, a network can follow any smooth curve that exists. That has been proved. Unfortunately, the proof does not say how to find the
             weights.""", dict(type="group", items=[curve(4), curve(16)]), "more neurons make finer steps"),
        step("A thousand at once", "All at the same time",
             """Is all this adding not terribly slow? No, for a very practical reason. A layer is nothing but a multiplication of two tables, and computers are fantastically good at that. A thousand small pictures go through a network with almost ten thousand weights in only two multiplications. Graphics chips can do thousands of such steps at the same time. They were built for video games, and turned out to be perfect for neurons. Without this lucky chance, today's networks would hardly
             exist.""", flow(("1,000 pictures", "cold"), ("one table of weights", "hi"), ("another one", "hi"), ("1,000 answers", "ok"), box_w=155), "two multiplications for a thousand pictures"),
        step("Three neurons", "What to remember",
             """To sum up. A single neuron only draws a straight line. If neurons in a middle layer pass on their answers, others can build on them, and hard questions become easy ones. After each layer, there must be a bend, or all layers together are just one line. With enough neurons, a network can follow any curve. Today, we have set all the weights by hand. With millions of weights, nobody can do that. So how does a network find them by itself? That is the most important question of
             all.""", light(), "simple parts that build on each other"),
    ]
