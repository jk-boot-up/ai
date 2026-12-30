"""The story of a budget, and of a surprisingly straight line."""

from course import bars, flow, step

TITLE = "Scaling Laws"
SUBTITLE = "Bigger model, or more text? The errors of small models follow a straight line. With it, you can look into the future."
ABOUT = """
Training a large model costs many millions. Nobody would like to find out only afterwards that it was too large, or that it had read too little.

Fortunately, there is a rule. If you train many small models and draw their errors in the right way, they lie on a straight line. Here, we find it by hand.
"""
WORDS = [("scaling law", "a rule for how the error falls with size, text or work"), ("power law", "twice as large always means the same share less"), ("logarithm", "makes a straight line out of such a rule"), ("compute budget", "how much calculating one can afford"), ("extrapolation", "going on with the line, to where nobody has measured yet")]
CODE = ["world", "error", "average", "rule", "best_split"]
CASES = [("Time to train, k weights, n examples", "O(n · k² + k³)", "the same", "the same"), ("Time to find the rule from m measurements", "O(m)", "O(m)", "O(m)"), ("Prediction", "close to what was measured: good", "a few times larger: usable", "far beyond: something else may become scarce")]
MISTAKES = [("Making only one of them larger", "Then the other one becomes the bottleneck, and the line bends"), ("Going on with the line for ever", "A rule holds as long as nothing new gets in the way"), ("Measuring each point only once", "Luck moves it up or down. Take the average of several.")]
USE = ["Before every expensive training"]
AVOID = ["If you cannot measure several small cases"]
EXERCISES = [("The error is 10 / weights. How much smaller does it get with twice as many weights?", "Half as large, always."), ("The budget is 40,000, and the model has 32 weights. How many examples are possible?", "40,000 / 32 = 1,250."), ("Why is the large model worse with 100 examples?", "It has more weights than examples, and so it learns every accident.")]
SOURCES = ["Kaplan and others, *Scaling Laws for Neural Language Models*, 2020; Hoffmann and others, *Training Compute-Optimal Large Language Models*, 2022."]
HERO = 4


def steps():
    return [
        step("Larger and larger models", "An expensive question",
             """Imagine that you may train one large model, just once. It costs as much as a new school. You have to decide beforehand how large it should be, and how much it should read. You cannot simply try it out! What do you do? You build small models first, many of them, and look for a pattern. In our tiny world, a model has to learn a wavy line. With eight weights, the error is about zero point zero eight. With sixteen, less than half of that. With thirty-two, it is one hundredth. Is there a rule in
             that?""", bars([("8 weights", 79, "bad", "0.079"), ("16", 28, "hi", "0.028"), ("32", 10, "ok", "0.010"), ("64", 3.6, "ok", "0.004")], w=290, title="the error"), "is there a rule in it?"),
        step("A straight line", "A straight line",
             """If you simply draw these errors, you get a curve that is hard to read. But there is a trick. You do not count one, two, three on the edges, but one, two, four, eight. Each step means twice as much. And suddenly, all the points lie on a straight line! In words: twice as many weights always mean sixty-four percent less error, no matter where you begin. That is a gift. You can put a ruler on a straight line, and simply go on. So you can say something about models that nobody has built
             yet.""", dict(type="chart", x=(2.8, 7.2), y=(-10, -3), xlabel="weights, doubled at each step", ylabel="error", xticks=[(3, "8"), (4, "16"), (5, "32"), (6, "64"), (7, "128")], yticks=[(-3.66, "large"), (-9, "small")], points=[(3, -3.66, "ok", ""), (4, -5.17, "ok", ""), (5, -6.63, "ok", ""), (6, -8.12, "ok", ""), (7, -8.4, "bad", "really")], lines=[([(2.9, -3.55), (7.1, -9.75)], "hi")]), "put a ruler on it, and go on"),
        step("A straight line", "And then it bends",
             """We try it out. From the first four models, the rule predicts for one hundred and twenty-eight weights: zero point zero zero one three. In truth, it is zero point zero zero three, more than twice as much. What went wrong? The large model had the same number of examples as all the others. So now it is no longer the size that is missing, but the reading! It is like in a kitchen. Twice as many cooks make twice as many soups, until there are no more pots. A rule only holds as long as nothing else becomes
             scarce.""", bars([("the rule says", 1.3, "hi", "0.0013"), ("it really is", 3, "bad", "0.0030")], w=290, title="the error with 128 weights"), "now something else is scarce"),
        step("More and more examples", "Small or large?",
             """So let us look at the examples. With only one hundred of them, the small model is much better than the large one. The large one has more weights than examples, and learns every little accident by heart. With four hundred, it catches up. With sixteen hundred, it is far ahead. And the small one? It hardly gets any better, no matter how much it reads. It is simply full. So neither of them is always right. A large model with little text is a waste, and so is a small model with a lot of
             text.""", dict(type="grid", rows=[["0.053", "0.237"], ["0.034", "0.049"], ["0.029", "0.009"], ["0.028", "0.003"]], row_labels=["100 examples", "400", "1,600", "6,400"], col_labels=["small model", "large model"], cell_w=125, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "2,1": "ok", "3,1": "ok"}), "each has its own time"),
        step("How to spend the budget", "How to spend the budget",
             """Now to the real question. Calculating costs money, and every example has to go through all the weights. So the budget is weights times examples. If you take a larger model, it can read less. With a budget of forty thousand, we try out everything. Eight weights: too stupid. One hundred and twenty-eight weights: they have hardly read anything. In the middle, with thirty-two weights, the error is smallest. There is always such a best place in the middle. If you miss it, you throw money out of the
             window.""", bars([("8 weights", 79, "bad", "0.079"), ("16", 28, "hi", "0.028"), ("32", 12, "ok", "0.012"), ("64", 13, "ok", "0.013"), ("128", 70, "bad", "0.070")], w=290, title="the error with the same budget"), "too small, too large, and just right"),
        step("Both have to grow", "Both have to grow",
             """What if the budget grows ten times? Then the best model has twice as many weights, and also five times as many examples. And ten times more, the same again. So you should never make just one of them larger. Both have to grow together. For a while, the large companies got this wrong. They built bigger and bigger models, and let them read too little. Then researchers measured carefully, as we have just done. After that, a model with fewer weights, but with more reading, beat others that were several times its
             size.""", dict(type="grid", rows=[["16", "250"], ["32", "1,250"], ["64", "6,250"]], row_labels=["small budget", "10 times", "100 times"], col_labels=["weights", "examples"], cell_w=120, marks={"0,0": "hi", "1,0": "hi", "2,0": "hi", "0,1": "ok", "1,1": "ok", "2,1": "ok"}), "a bigger model, and more reading"),
        step("A straight line", "What to remember",
             """To sum up. Before you do something expensive, try it out on a small scale. The errors follow a simple rule: each doubling brings the same share less. Drawn in the right way, that is a straight line, and you can go on with it. But it bends as soon as something else becomes scarce. For every budget, there is a best size, and with more money, both the model and the text have to grow. We have found this in a toy world. Does it also hold for real language? We will test that
             next.""", flow(("many small ones", "cold"), ("find the line", "hi"), ("then build a large one", "ok"), box_w=165), "measure small, and then build large"),
    ]
