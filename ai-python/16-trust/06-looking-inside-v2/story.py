"""The story of twelve things in six units, and a helper that takes them apart."""

from course import bars, flow, step

TITLE = "Looking Inside a Network"
SUBTITLE = "One unit calls for a cake, a dog, a ship and the sun. That makes no sense at all, until a small helper untangles it."
ABOUT = """
In our network by hand, one unit was fond of a single digit. In large models, it is nearly always different: a unit calls for many things that have nothing to do with each other. There are more things in the world than units, and so several have to share.

You build such a network yourself, with twelve things in six units. Then you train a small helper next to it, which takes the things apart again. After that, there is a knob for each of them, and you can turn it.
"""
WORDS = [("superposition", "more things than units, and so several things share the same units"), ("polysemantic", "a unit that calls for several things which do not belong together"), ("sparse autoencoder", "the helper: many units, of which only a few may call at a time"), ("feature", "a unit of the helper that stands for one thing"), ("steering", "turning one of these knobs, and letting the network go on calculating")]
CODE = ["Narrow", "Helper", "Helper.learn", "alike", "own_unit", "switch"]
CASES = [("Time for one picture, with u units and m units in the helper", "O(u · m)", "O(u · m)", "O(u · m)"), ("Space for the helper", "O(u · m)", "O(u · m)", "O(u · m), and for large models that is enormous"), ("Things that get a unit of their own", "all of them", "most of them", "none, if calling costs nothing")]
NOTE = "Here, we know what is in the pictures, and so we can check the helper. In a real language model, nobody knows that beforehand. There, people read hundreds of examples for each unit, and guess what they have in common."
BIGGER = "For a real language model, helpers with millions of units have been trained. That takes a hall of graphics chips and very much memory. The idea is exactly the one from this project."
MISTAKES = [("Giving a unit a name because of one example", "Look at all the pictures for which it calls, and also at those for which it is silent"), ("Making calls too cheap", "Then many units call at the same time, and everything stays tangled up"), ("Believing that the helper has found everything", "It only finds what occurs often enough. Rare things may remain hidden.")]
USE = ["If you want to know what a network stores, or if you want to change one single thing in it"]
AVOID = ["As a proof that a model is harmless. You only see what the helper has found."]
EXERCISES = [("Why can twelve things live in six units without getting mixed up?", "Because only one or two of them are there at the same time. If all twelve came at once, it would go wrong."), ("What happens if calling costs nothing?", "About five units call at the same time, and only 2 of 12 things get a unit of their own."), ("How do you check that a unit really stands for the dog?", "Turn it to zero, and see whether the dog disappears, and nothing else.")]
SOURCES = ["Elhage and others, *Toy Models of Superposition*, 2022; Bricken and others, *Towards Monosemanticity*, 2023; Cunningham and others, *Sparse Autoencoders Find Highly Interpretable Features in Language Models*, 2023."]
HERO = 2


def steps():
    return [
        step("Twelve things in six units", "Twelve things in six units",
             """A small network looks at pictures. There can be twelve things in them: a dog, a ship, snow, a cake, and so on. But inside, it has only six units. How is that supposed to work? One would think that half of the things have to be thrown away. But in the end, practically all the answers are right. The trick is that in most pictures, there are only one or two things. So the network lets them share, like twelve colleagues with six desks, who are hardly ever in the office on the same day. That goes well, as long as not all of them come at
             once.""", flow(("12 things", "cold"), ("6 units", "hi"), ("12 things", "ok"), box_w=125), "six desks for twelve colleagues"),
        step("What does a unit mean?", "What does a unit mean?",
             """Now we want to know what a unit stands for. We look at the first one, and write down when it calls. For the cake. And for the dog. For bread, for the ship, and for the sun. What do they have in common? Nothing at all! The next one calls for cats, trains and soup. How many things have a unit to themselves? Not a single one. That is exactly what people found in large language models, and for years, it drove them to despair. Looking at single units is like listening to a radio on which eight stations are playing at the same
             time.""", dict(type="grid", rows=[["cake, dog, bread, ship"], ["cat, train, cake, dog"], ["rain, snow, sun, car"]], row_labels=["one unit", "another one", "and another"], cell_w=210, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad"}), "eight stations on one radio"),
        step("A helper takes them apart", "A helper takes them apart",
             """So we train a helper. It sits next to the network, and sees only the six numbers inside. It has much more room, twenty-four units. And it gets a strange rule: you have to be able to put the six numbers together again, but calling costs something. So it tries to manage with as few calls as possible. What does it come up with? It gives each thing a unit of its own. Now, all twelve have one. The best unit for the dog follows it by ninety-seven percent, and before, it was thirty-six. And nobody ever told the helper that there are
             dogs.""", bars([("dog, before", 36, "bad", "36%"), ("dog, after", 97, "ok", "97%"), ("snow, before", 42, "bad", "42%"), ("snow, after", 97, "ok", "97%")], w=250, top=100, title="how well one unit follows it"), "each station on a wavelength of its own"),
        step("Calls that cost nothing", "Calls that cost nothing",
             """Is this price for calling really necessary? We try it without. The helper can now shout as much as it likes. About five of its units call at the same time, and only two of the twelve things have a unit to themselves. It copies the six numbers perfectly, but it has understood nothing. With a small price, only one or two units call, and everything is untangled. It is like with telegrams, in which every word cost money. People thought about what they really wanted to say. Sometimes, a little scarcity brings
             clarity.""", bars([("costs nothing", 2, "bad", "2 of 12"), ("costs a little", 12, "ok", "12 of 12")], w=260, top=12, title="things with a unit of their own"), "like a telegram, in which every word costs money"),
        step("Turn one knob", "Turn one knob",
             """Now we have something wonderful: a knob for each thing. We show the network a picture with a dog. It says: dog. Then we turn the knob for the dog to zero, and touch nothing else. Now it says: nothing there. The picture is still the same. We leave the dog alone, and turn up the knob for snow. It says: dog, and snow. In the first version, we pushed the whole network in one direction, and hoped for the best. Now we can reach in and change one single thought. With large language models, people have done exactly
             that.""", dict(type="grid", rows=[["dog"], ["nothing"], ["dog, snow"]], row_labels=["as it is", "dog to zero", "snow turned up"], cell_w=140, marks={"0,0": "cold", "1,0": "bad", "2,0": "ok"}), "one knob for one thought"),
        step("A helper takes them apart", "What to remember",
             """To sum up. In networks, there are more things than units, and so several of them share. That is why single units often make no sense. A helper with a lot of room, for which calling costs something, takes them apart again. Afterwards, there is a knob for each thing, and by turning it, you can check whether you are right. That does not yet explain a whole model, but it is a window. We have now looked into a model from the inside. Next, we do it from the outside, and not in a friendly way. We attack our own assistant, before somebody else
             does.""", flow(("tangled", "bad"), ("a helper", "hi"), ("a knob for each", "ok"), box_w=135), "a window into the network"),
    ]
