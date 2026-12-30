"""The story of a mechanic who listens to a deep network."""

from course import bars, flow, step

TITLE = "Activations and Starting Values with PyTorch"
SUBTITLE = "Hang an ear on every layer, and hear where the signal is lost. And find the neurons that have fallen asleep."
ABOUT = """
When a network does not learn, most people change something at random and hope. A good mechanic listens first.

PyTorch lets you hang a small ear, called a hook, on every layer. Then you hear how strong the signal is, how much blame arrives, and which neurons never say anything at all.
"""
WORDS = [("hook", "a small function that listens when a layer has done its work"), ("dead relu", "a neuron that says zero to every example and so never learns again"), ("gelu", "like relu, but round in place of a sharp corner; used in most language models"), ("initialisation", "setting the weights before the start")]
CODE = ["deep", "listen", "blame", "asleep"]
CASES = [("Time to listen, L layers of width w", "O(L · w²): one pass", "the same", "the same"), ("Space", "O(L)", "O(L)", "O(L · w) if you keep everything you hear"), ("Learning", "good start: begins at once", "a few sleeping neurons do no harm", "wrong start: never begins")]
MISTAKES = [("Leaving the ears on", "Take the hooks off again, or they slow everything down"), ("Too large steps with relu", "Neurons fall asleep and never wake up. Take smaller steps, or gelu."), ("Looking only at the loss", "Look at the blame in the first and in the last layer. If they differ by a factor of a million, you know why nothing happens.")]
USE = ["Whenever a network does not learn"]
AVOID = ["Sigmoid in the hidden layers"]
EXERCISES = [("The loss stays at 0.69 for yes and no. What does that mean?", "The network is guessing. 0.69 is the surprise of a coin toss."), ("Why does a sleeping neuron never wake up?", "Its output is zero for every example, and its slope as well. So no blame reaches its weights."), ("A few sleeping neurons are there from the start. Is that bad?", "No. In the example 12% sleep, and it learns perfectly.")]
SOURCES = ["He, Zhang, Ren and Sun, 2015; Hendrycks and Gimpel, *Gaussian Error Linear Units*, 2016."]
HERO = 1


def steps():
    return [
        step("A deep network", "It does not learn",
             """You have built a deep network. Twelve hidden layers, forty-six thousand weights, and everything looks right. You press the button, and nothing happens. The loss stays where it is, minute after minute. What now? Most people begin to turn all the knobs at random. A good mechanic does something else. Before he takes a screwdriver, he listens to the engine. In our case, that is even easy. We can hang an ear on every layer, and hear how strong the signal is that comes
             through.""", flow(("in", "cold"), ("12 layers", "hi"), ("out: nothing", "bad"), box_w=140), "before you turn the knobs, listen"),
        step("An ear on every layer", "Hang an ear on every layer",
             """We send some examples through and write down what each ear hears. With small starting weights, almost nothing is left after one layer, and in the middle there is silence. With large ones, it is a roar: thousands in the middle, and an explosion at the end. With a good start, it is zero point six after the first layer, zero point six in the middle, and zero point six at the end. That is what a healthy network sounds like. It takes only a few seconds to check
             this.""", bars([("small start", 0, "bad", "gone"), ("good start", .61, "ok", "0.61"), ("large start", 2, "bad", "exploded")], w=300, title="what the last ear hears"), "a healthy network is equally loud everywhere"),
        step("Where the blame arrives", "Listen to the way back",
             """The way forwards is only half of it. On the way back, the blame must reach the first layer, or it learns nothing. So we measure how much arrives. With the sigmoid, there is a quarter at the last layer, and at the first one, nothing at all. The front of the network does not even know that something went wrong. With tanh, relu and a newer one called gelu, about zero point zero two to zero point zero three arrives. That is not much, but it is
             enough.""", bars([("sigmoid", 0, "bad", "gone"), ("tanh", .019, "ok", "0.019"), ("relu", .028, "ok", "0.028"), ("gelu", .03, "ok", "0.030")], w=300, title="blame that reaches the first layer"), "with the sigmoid, the front layers hear nothing"),
        step("Who learns", "Who learns?",
             """Now we let all of them learn, and the ears were right. The sigmoid stays at zero point six nine. Keep this number in mind! With yes and no, it means that the network is just tossing a coin. Relu with a start that was too small stays there, too. Tanh, relu and gelu with a good start all go down to zero. So we could have known the result before the training, only by listening. That saves hours, and with large models, even weeks.""",
             bars([("sigmoid", .69, "bad", "0.69"), ("relu, small start", .69, "bad", "0.69"), ("tanh", 0, "ok", "0.00"), ("relu", 0, "ok", "0.00"), ("gelu", 0, "ok", "0.00")], w=290, top=.8, title="surprise after 200 rounds"), "0.69 means tossing a coin"),
        step("Neurons that are asleep", "Neurons that are asleep",
             """There is one more illness, and only relu gets it. It says zero to everything below zero. What if a neuron is below zero for every single example? Then it always says zero, gets no blame, and so it can never change. It has fallen asleep, and will never wake up. At the start, twelve percent are asleep. With small steps while learning, there are even fewer afterwards. With steps twenty times as large, it is thirty percent. They were kicked so hard that they landed in the dark. Gelu has a round corner, and lets a little
             through.""", bars([("before learning", 12, None, "12%"), ("small steps", 4, "ok", "4%"), ("large steps", 30, "bad", "30%")], w=300, top=60, title="neurons that always say zero"), "large steps put neurons to sleep"),
        step("An ear on every layer", "What to remember",
             """To sum up. If a deep network does not learn, do not guess, but listen. Hang an ear on every layer, and check whether the signal stays equally loud. Then look at whether the blame arrives at the first layer. Take a good start, and relu or gelu in the hidden layers. If too many neurons are asleep, take smaller steps. And if the loss stays at zero point six nine, you know that the network is only tossing a coin. Five minutes of listening can save you a week of
             waiting.""", flow(("listen forwards", "cold"), ("listen backwards", "hi"), ("then train", "ok"), box_w=165), "listen first, then turn the knobs"),
    ]
