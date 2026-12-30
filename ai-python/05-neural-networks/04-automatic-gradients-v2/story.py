"""The story of a thousand lemonade stands."""

from course import bars, flow, step

TITLE = "Automatic Gradients with PyTorch"
SUBTITLE = "The same numbers with a memory, but now a thousand lemonade stands answer at once."
ABOUT = """
PyTorch does what our small engine did, only with whole tables in place of single numbers. That makes it thousands of times faster, and it runs on graphics chips as well.

Two traps catch nearly every beginner: slopes that pile up, and results that have lost their memory. Both are shown here, together with a rule that we write ourselves.
"""
WORDS = [("tensor", "a table with any number of dimensions"), ("`requires_grad`", "this tensor wants to know its slope"), ("`backward()`", "sends the blame back through the memory"), ("`no_grad()`", "calculates without remembering, for example when the model is only used"), ("straight-through", "pretending on the way back that rounding never happened"), ("gradcheck", "PyTorch compares its slopes with trying it out")]
CODE = ["profit", "slopes", "climb", "Doubt", "second_slope"]
CASES = [("Time for all slopes, n operations", "O(n), about as long as forwards", "O(n), about two to three times", "O(n)"), ("Space", "O(1) without a memory", "O(n): all numbers in between are kept", "O(n)"), ("Slope of the slope", "O(n) in one direction", "O(n) in one direction", "O(inputs · n) for the full table")]
MISTAKES = [("Slopes pile up", "Clear them before each round, with `zero_grad()`"), ("Changing a weight inside the formula", "Do the step within `no_grad()`"), ("Storing the loss itself in a list", "It keeps its whole memory. Store `loss.item()`.")]
USE = ["For everything that is to be learned with slopes"]
AVOID = ["Steps that have no slope at all, such as choosing the largest one. There you need a trick."]
EXERCISES = [("Why is the slope 18 after asking three times?", "6 + 6 + 6. PyTorch adds, because a number may be used in several places."), ("What is the slope of rounding, really?", "Zero nearly everywhere. Nothing could be learned through it, and that is why we pretend."), ("At which price is the profit highest with three lemons?", "At 3.05, where the slope is zero.")]
SOURCES = ["Paszke and others, *PyTorch*, 2019; Bengio, Léonard and Courville, 2013, for the straight-through trick."]
HERO = 2


def steps():
    prices = [1 + i * 5 / 24 for i in range(25)]
    return [
        step("The same answers", "The same stand, a new engine",
             """The lemonade stand is back. We have built our own small engine, in which every number remembers where it comes from. That was good for understanding. But for a real network, it would be much too slow, because each single number carries its own backpack. Now we take a library that many researchers use every day. We write down the same formula, and ask the same question. The answers are the same, too: one more on the price brings twenty-one, and one more lemon costs five. So there is no magic
             inside.""", bars([("one more on the price", 21, "ok", "+21.0"), ("one more lemon", -5.2, "bad", "-5.2")], w=260), "the same slopes as in our own engine"),
        step("What it remembers", "It remembers as well",
             """You can look into the memory of the result. The profit says: I come from a multiplication. Before that, there was an addition, and before that a subtraction, and right at the beginning stands the price. It is the same family tree as before. The difference is that at each place there can be a whole table, with a thousand or a million numbers. The library remembers only one single step for all of them. So the memory stays small, and the work can be done in one
             go.""", flow(("multiply", "ok"), ("add", "hi"), ("subtract", "hi"), ("the price", "cold"), box_w=130), "from the result back to the beginning"),
        step("A thousand stands at once", "A thousand stands at once",
             """Now it gets impressive. A thousand stands try a thousand different prices, from one to six. We ask only once, and get a thousand slopes back. As long as the slope is above zero, it is worth raising the price. At three point zero five, it is exactly zero, and from there on the profit falls. So the best price lies there, if there are three lemons in the jug. You have just found the top of a hill, without drawing the hill. The slope alone has told
             you.""", dict(type="chart", x=(1, 6), y=(-40, 60), xlabel="price", ylabel="profit", lines=[([(p, (40 - 10 * p + 12) * (p - .9)) for p in prices], "cold")], points=[(3.05, (40 - 30.5 + 12) * 2.15, "ok", "slope zero")]), "at the top of the hill, the slope is zero"),
        step("Two traps", "Two traps",
             """There are two traps, and nearly everybody falls into them. The first one: if you ask for the slope three times, you get eighteen in place of six. The library adds up everything that comes back, and nobody has cleared the table in between. So before each round, wipe it clean. The other trap: sometimes a result has no memory, because somebody switched it off, to save space. Then nothing can come back, and the network does not learn. If a network does not learn at all, look at these two things
             first.""", bars([("asked once", 6, "ok", "6"), ("asked three times", 18, "bad", "18")], w=290), "clear the slopes before each round"),
        step("The slope of the slope", "The slope of the slope",
             """The library can even ask about the slope itself. Take a number to the power of three, at the place three. The slope is twenty-seven. And how quickly does this slope grow? By eighteen for each step. In a car, that would be the speed, and how hard you press the pedal. Most networks do not need this. But sometimes it is useful to know whether the ground below you is bent or flat, and a few clever methods use it for larger steps. It is good to know that it
             works.""", bars([("the slope", 27, "cold", "27"), ("how fast the slope grows", 18, "hi", "18")], w=260), "speed, and how hard you press the pedal"),
        step("A rule of our own", "A rule of our own",
             """Finally, we teach the library something. Suppose that a number has to be rounded, perhaps to save space. Two point three becomes two. But rounding is like a staircase: flat everywhere, and so the slope is zero. The blame would get stuck there, and everything before it would never learn. So we write our own rule. On the way forwards, we round. On the way back, we simply pretend that nothing happened, and pass the slope on. That is a little white lie. But it works, and large models are made smaller in this
             way.""", flow(("2.3", "cold"), ("rounded: 2", "hi"), ("times 5: 10", "ok"), back="the slope 5 passes straight through", box_w=140), "round on the way there, pretend on the way back"),
        step("A thousand stands at once", "What to remember",
             """To sum up. A library with automatic gradients does the same as our own small engine: it remembers how everything was calculated, and walks back. But it does so with whole tables, and that makes it fast. You only write down the way forwards. Clear the slopes before each round, and make sure that the memory is switched on while you are learning. If something has no useful slope, you can write a rule of your own. With this tool, we can now build networks as large as we
             like.""", flow(("write the way forwards", "cold"), ("ask once", "hi"), ("a slope for everything", "ok"), box_w=190), "forwards by you, backwards by the library"),
    ]
