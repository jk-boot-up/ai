"""The story of a shop whose customers like a coupon or a letter, but not both."""

from course import bars, flow, step

TITLE = "A Small Network in Java"
SUBTITLE = "A coupon helps, a letter helps, and both together annoy people. One neuron never understands that. Three more in between do."
ABOUT = """
One neuron adds up what speaks for something and what speaks against it. It fails as soon as two things mean something else together than alone.

A few neurons in between solve this. The clever part is how they learn: the mistake at the end is sent backwards, and every neuron gets its share of the blame. This is called backpropagation, and here it is in about fifteen lines of plain Java.
"""
WORDS = [("hidden layer", "the neurons between the inputs and the answer"), ("backpropagation", "sending the mistake backwards, so that every weight knows its share"), ("blame, or gradient", "how much, and in which direction, a number has contributed to the mistake"), ("seed", "the starting number for chance, so that a run can be repeated")]
CODE = ["Network.predict", "Network.correct", "Network.measuredSlope"]
CASES = [("Time for one step, w weights", "O(w)", "O(w)", "O(w)"), ("Rounds until it is learned", "some hundreds", "one to five thousand", "never, from an unlucky start"), ("Space", "O(w)", "O(w)", "O(w)"), ("Success with two neurons in between", "", "44 of 50 starts", ""), ("Success with three", "", "50 of 50 starts", "")]
NOTE = "The simple rival is one neuron. It stays at fifty percent for ever, however long it learns."
MISTAKES = [("Starting with all weights at zero", "Then all hidden neurons get the same blame and stay twins for ever. Start with different small numbers"), ("Trusting your own backward step", "Compare it with a measured slope, as the test does. A wrong sign often still learns a little"),
            ("As few neurons as possible", "It could work, but it often gets stuck. A few more make learning easier")]
USE = ["To understand what happens inside every network, however large", "Very small tasks, where a library would be too much"]
AVOID = ["Real training: in Python, libraries calculate the backward step by themselves, and on graphics chips"]
EXERCISES = [("How many adjustable numbers does a network with two inputs and eight hidden neurons have?", "Each hidden one has two weights and a bias: 24. The last one has eight weights and a bias: 9. Together 33."), ("Give the network a third input: has the customer bought before? What has to change in the class?", "Nothing. Only the first number of the constructor and the examples."),
             ("Why must the blame be calculated before the weights are changed?", "It is the blame for the answer that was given with the old weights. With half of them new, it would belong to neither.")]
SOURCES = ["The customers are invented. The puzzle is the classic \"one or the other, but not both\". The backward step: Rumelhart, Hinton and Williams, 1986."]
HERO = 2
NAMES = ["nothing", "a coupon", "a letter", "both"]


def net(marks=(None, None, None), out=None):
    return dict(type="tree", nodes=[("o", "buys?", out), ("a", "one", marks[0]), ("b", "two", marks[1]), ("c", "three", marks[2])], edges=[("o", "a"), ("o", "b"), ("o", "c")])


def steps():
    return [
        step("What the customers did", "Too much of a good thing",
             """A small shop writes to its customers. Some get a coupon, and they buy something. Some get a friendly letter, and they buy, too. So the owner has a bright idea. Let us send both! And nobody buys anything. Too much advertising, people say, and throw it away. For you, this is easy to understand. A coupon is good, a letter is good, and both together are bad. For a machine that only adds things up, it is a nightmare. Two good things should be twice as good, shouldn't they?""",
             dict(type="grid", rows=[["did not buy"], ["bought"], ["bought"], ["did not buy"]], row_labels=NAMES, marks={"0,0": "bad", "1,0": "ok", "2,0": "ok", "3,0": "bad"}), "both together are worse than one"),
        step("One neuron tries", "One neuron gives up",
             """First we ask a single neuron. It gives the coupon a weight, the letter a weight, and adds them up. It learns for five thousand rounds. And then it says: fifty percent. For nothing, fifty. For the coupon, fifty. For the letter, fifty, and for both, fifty. It has not become stupid. This is really the best that it can do. If it gives the coupon more, then the case with both gets worse. Every step forward is also a step back. More practice does not help. It needs a different shape.""",
             bars([(n, 50, "bad", "50%") for n in NAMES], w=280, title="chance to buy"), "after five thousand rounds, still a coin"),
        step("Three neurons in between", "Company in between",
             """So we put three more neurons in between. They look at the coupon and the letter, and each makes its own remark. The last neuron no longer sees the post at all. It only hears these three remarks, and decides. Altogether, the network has thirteen numbers that can be adjusted. At the start, they are drawn by chance, so the answers are nonsense. By chance, and not zero? Yes, and that is important. If all three began in the same way, they would learn the same, and stay triplets for ever.""",
             net(("cold", "cold", "cold"), "hi"), "three remarks, and one that decides"),
        step("The blame goes backwards", "Whose fault was it?",
             """Now comes the idea that has made all of today's AI possible. A letter was sent, and the truth is a clear yes. The network says seventy-eight percent, so something was missing. Whose fault was it? We go backwards. The last neuron knows how wrong it was. It asks each of the three: how loudly did you speak, and how much did I listen to you? From that, each one gets its share of the blame, some with a plus and some with a minus. And is this calculation right? We can check it. Move one weight a tiny bit, and measure what happens. Both ways give the same number.""",
             bars([("one", 10, "hi", "+0.010"), ("two", 36, "bad", "-0.036"), ("three", 6, "hi", "+0.006")], w=300, title="share of the blame"), "each neuron gets its own share"),
        step("Learning", "The knot comes undone",
             """With this blame, every number can take its small step, and the network practises. After a hundred rounds, it still looks bad. Everything is close to fifty percent, just like before. It would be easy to give up now. But after a thousand rounds, the knot has come undone. Nothing sent: zero percent. The coupon: ninety-nine. The letter: ninety-nine. And both: one percent. It has understood that two good things can be bad together. Networks often learn like this. For a long time, nothing happens, and then it goes quickly.""",
             dict(type="grid", rows=[["40%", "52%", "52%", "54%"], ["0%", "99%", "99%", "1%"]], row_labels=["100 rounds", "1000 rounds"], col_labels=NAMES, marks={"0,0": "bad", "0,1": "bad", "0,2": "bad", "0,3": "bad", "1,0": "ok", "1,1": "ok", "1,2": "ok", "1,3": "ok"}), "first nothing happens, and then everything"),
        step("What the neurons in between look for", "What did they find?",
             """What do the three in between do now? We look inside. The first one only reacts to a coupon without a letter. The second one reacts when nothing was sent. And the third one, to a letter without a coupon. When both arrive, all three stay silent. Nobody gave them these jobs! They divided the work among themselves, because this was useful. And now the last neuron has an easy life. Somebody reports a coupon alone or a letter alone, so it says yes. In large networks the same thing happens with edges, faces and words.""",
             dict(type="grid", rows=[["", "on", ""], ["on", "", ""], ["", "", "on"], ["", "", ""]], row_labels=NAMES, col_labels=["one", "two", "three"], marks={"0,1": "bad", "1,0": "ok", "2,2": "ok"}), "each has found its own job"),
        step("Does it always work", "Good luck and bad luck",
             """One last question. Was that luck? The beginning is drawn by chance, after all. So we let the network start fifty times. With one neuron in between, it never works. With two, it works forty-four times, and six times it gets stuck. Two would be enough in theory, but there is no room for a bad start. With three, it works every single time. This is a surprising lesson, and it also holds for the giants. A network that is larger than necessary is often easier to train.""",
             bars([("1 in between", 0, "bad", "0 of 50"), ("2 in between", 44, "hi", "44 of 50"), ("3 in between", 50, "ok", "50 of 50"), ("8 in between", 50, "ok", "50 of 50")], w=280, title="learned"), "a little more room makes learning easier"),
        step("Learning", "What to remember",
             """To sum up. One neuron can only add things up. If two things mean something else together, it is lost. Neurons in between make their own remarks, and the last one decides with their help. They learn because the mistake travels backwards, and everybody gets a fair share of the blame. The start has to be different for each of them, and a little more room than necessary helps. This is how every large model learns, too. Only that it has billions of numbers instead of thirteen, and that this is done in Python, on special chips.""",
             flow(("forwards: the answer", "cold"), ("backwards: the blame", "hi"), ("a small step", "ok"), back="again and again"), "forwards, backwards, one small step"),
    ]
