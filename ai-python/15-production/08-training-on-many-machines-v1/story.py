"""The story of four workers who share one task."""

from course import bars, flow, step

TITLE = "Training on Many Machines"
SUBTITLE = "The large models learn on thousands of machines at the same time. How do you share such work, so that in the end, everybody has the same result?"
ABOUT = """
One machine would need centuries for a large model. So the work is shared: everybody takes some of the examples, or everybody takes a part of the model. And in between, they have to talk to each other all the time.

Here, you play that through on one computer, with four workers, and count every number that travels between them. The result is exactly the same as if one had done it alone.
"""
WORDS = [("data parallelism", "everybody has the whole model, but different examples"), ("pipeline parallelism", "everybody has a few layers, as on an assembly line"), ("all-reduce", "everybody ends up with the sum of all the parts"), ("ring", "each one only talks to the neighbour"), ("gradient", "in which direction the weights should change")]
CODE = ["alone", "Wire", "through_a_boss", "in_a_ring", "share_the_examples", "share_the_layers", "seconds"]
CASES = [("Numbers over the busiest desk, w weights, n workers", "O(w), in a ring", "O(w)", "O(n · w), through a boss"), ("Work for each with m examples", "O(m · w / n)", "O(m · w / n)", "O(m · w / n)"), ("Space for each", "O(w / n), if the layers are shared", "O(w)", "O(w)")]
NOTE = "The four workers live in one program here and take turns, so nothing gets faster. What is real are the results and the counted numbers. The seconds at the end are worked out: one second of work, a billion weights, and a line for ten billion numbers a second."
BIGGER = "For the real thing, you need several graphics chips with a fast connection. Two of them are enough to try it out. The very large models learn on thousands, for weeks."
MISTAKES = [("Forgetting to divide by the number of workers", "Then everybody takes steps that are much too large"), ("Giving all of them the same examples", "Then they all do the same work, and nothing is won"), ("Adding machines when the line is the problem", "They then wait for each other even longer")]
USE = ["If the training takes days, or if the model does not fit into one machine"]
AVOID = ["As long as one machine is enough. That is simpler, and nothing has to travel."]
EXERCISES = [("512 examples are shared among 4 workers. How many does each one get?", "128."), ("In a ring of 4, each one passes on a quarter at a time. How many times?", "Six: three times for adding up, and three times for handing round."), ("Why are 64 workers not 64 times as fast?", "The work gets smaller, but the talking does not.")]
SOURCES = ["Rabenseifner, *Optimization of Collective Reduction Operations*, 2004; Huang and others, *GPipe*, 2018; Rajbhandari and others, *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*, 2020."]
HERO = 2


def steps():
    return [
        step("Too much for one", "Too much for one",
             """You want to pick the apples in a huge orchard. Alone, you would still be there at Christmas. So you ask three friends to help. Now you have to agree on who does what, and how you bring everything together at the end. It is just the same with large models. One machine would need many years for them. We play it through with something small: a network with about five thousand weights, and five hundred and twelve examples. One worker could easily manage that alone. That is exactly why it is good for practising. We know what has to come out, and can check whether the four have worked
             properly.""", flow(("one, for years", "bad"), ("many, for weeks", "ok"), box_w=170), "many hands, but who does what?"),
        step("Everybody takes a part of the examples", "Everybody takes some of the examples",
             """The first way: everybody gets a copy of the whole model, but only a quarter of the examples. Each one works out in which direction the weights should change, as seen from their own examples. That gives four opinions. They are added up, and divided by four. Then all of them change their weights in the same way, and all four copies stay the same. We compare that with one worker who has done everything alone. The result is the same, except for tiny rounding differences. So it is not a trick that is only roughly right. It is the same calculation, only shared
             out.""", dict(type="grid", rows=[["whole model", "128"], ["whole model", "128"], ["whole model", "128"], ["whole model", "128"]], row_labels=["Anna", "Ben", "Carla", "David"], col_labels=["has", "examples"], cell_w=120, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok", "3,1": "ok"}), "four copies, and different examples"),
        step("Who carries the most", "The boss, or a ring?",
             """How do you add up four opinions? The obvious way is that everybody sends theirs to the boss, who adds them up, and sends the result back. With four, that works. With sixteen, it all piles up on the desk of the boss, more than a hundred and fifty thousand numbers. The others are waiting. So the workers sit down in a circle. Each one cuts their pile into pieces, and only ever hands one piece to the neighbour. After a few rounds, everybody has the complete sum. And now nobody carries more than ten thousand numbers, no matter how many are sitting in the
             circle.""", bars([("boss, 4 workers", 31104, "hi", "31,104"), ("boss, 16 workers", 155520, "bad", "155,520"), ("ring, 4 workers", 7776, "ok", "7,776"), ("ring, 16 workers", 9720, "ok", "9,720")], w=240, title="numbers over the busiest desk"), "in the circle, nobody is overloaded"),
        step("An assembly line", "An assembly line",
             """But what if the model is so large that it does not even fit into one machine? Then a copy for everybody is no use. So we share out the model itself. Each worker gets one layer, as on an assembly line. The first one does their part, and passes the half-finished work on to the next one. At the end, it goes back along the line. Again, the result is the same as alone. But one hundred and thirty-one thousand numbers have travelled, much more than before. And while the last one is working, the first one has nothing to do. So in practice, the next examples follow right
             behind.""", flow(("first layer", "cold"), ("second layer", "hi"), ("third layer", "ok"), back="and back again", box_w=135), "everybody has only one part of the model"),
        step("Twice as many, twice as fast", "Twice as many, twice as fast?",
             """If four workers are good, then sixty-four must be great! We work it out. With two, it is one point seven times as fast. With four, two and a half times. With eight, a little more than three times. And with sixty-four, not even five times! What happened? The work gets smaller with every worker. But the talking does not. In the end, everybody spends most of the time handing round pieces. You know that from meetings. That is why the connection between the machines is just as important as the machines themselves, and often just as
             expensive.""", bars([("2 workers", 1.7, "ok", "1.7"), ("4 workers", 2.5, "ok", "2.5"), ("8 workers", 3.3, "hi", "3.3"), ("64 workers", 4.7, "bad", "4.7")], w=280, title="times as fast"), "the work gets smaller, the talking does not"),
        step("Who carries the most", "What to remember",
             """To sum up. There are two ways of sharing. Either everybody has the whole model and some of the examples, or everybody has a part of the model. Both give the same result as one machine alone. The opinions are best added up in a ring, because then nobody is overloaded. If the model is too large for one machine, an assembly line helps, but then a lot of half-finished work has to travel. And more machines only help as long as they do not spend all their time talking. In the next version, real programs run side by side, and a library does the talking for
             them.""", flow(("share the examples", "cold"), ("or the model", "hi"), ("add up in a ring", "ok"), box_w=150), "share the work, and keep the talking short"),
    ]
