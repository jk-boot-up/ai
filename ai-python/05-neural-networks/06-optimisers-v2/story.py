"""The story of a race on a real mountain."""

from math import cos

from course import bars, flow, step

TITLE = "Optimisers with PyTorch"
SUBTITLE = "The hikers race on a real mountain: a network that learns to read digits. Who wins depends on the shoes."
ABOUT = """
A valley with two directions is nice, but a real network has thousands. Here, four ways from the library compete with almost nine thousand weights.

The winner may surprise you. And you learn what really matters in practice: the size of the steps, a plan for them, and how many examples to look at before each step.
"""
WORDS = [("optimiser", "the object that changes the weights after each walk back"), ("batch", "a handful of examples that share one step"), ("warm-up", "small steps at the very beginning"), ("cosine schedule", "steps that shrink smoothly to zero"), ("weight decay", "pulls all weights a little towards zero in each step")]
CODE = ["schedule", "learn", "network"]
CASES = [("Time for one round, n examples, w weights", "O(n · w)", "O(n · w)", "O(n · w)"), ("Steps in one round, handfuls of b", "n / b", "n / b", "n for handfuls of one"), ("Extra space", "O(1) plain", "O(w) ball", "O(w): Adam keeps two numbers for each weight")]
MISTAKES = [("Comparing optimisers with the same step size", "Each one needs its own. Search for it in steps of ten."), ("Forgetting to clear the slopes", "`zero_grad()` before each walk back"), ("Larger handfuls with the same step size", "Fewer steps are taken. Make the steps larger as well.")]
USE = ["AdamW with a warm-up and a cosine as a safe start"]
AVOID = ["Changing five settings at the same time"]
EXERCISES = [("There are 1,297 digits and handfuls of 32. How many steps are there in one round?", "41, because the last handful is smaller."), ("Why does Adam fail with steps of 0.3?", "It always moves by about that much, however small the slope is. That is far too much for weights around 0.1."), ("Why does plain walking need larger steps than Adam?", "Its step is multiplied by the slope, and that is often tiny.")]
SOURCES = ["The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.", "Loshchilov and Hutter, *Decoupled Weight Decay Regularization*, 2019, and *SGDR*, 2017, for the cosine."]
HERO = 0


def steps():
    return [
        step("The same race for all", "A race on a real mountain",
             """Our hikers have practised in a small valley. Now they go to a real mountain. A network should learn to read handwritten digits. It has almost nine thousand weights, so the mountain has nine thousand directions. All of them start at the same place, and see the same digits. Adam is off like a rocket, and after one round he is far ahead. But after ten rounds, the rolling ball has overtaken him! It reads almost ninety-eight percent correctly, and Adam about ninety-six. The plain steps come last, with
             ninety.""", bars([("plain steps", 90.2, "bad", "90.2%"), ("rolling ball", 97.8, "ok", "97.8%"), ("Adam", 95.6, "hi", "95.6%")], w=300, top=100, title="read correctly after ten rounds"), "Adam starts fast, and the ball wins here"),
        step("How large may a step be", "The size of the shoes",
             """Is Adam worse, then? Not so fast. Look at the size of the steps. With tiny steps, plain walking does not move at all, while Adam is already well on his way. With large ones, plain walking suddenly gets good, and Adam falls off the mountain. So each of them needs his own shoe size, and the race before was not quite fair. If you compare two methods, you must look for a good step size for each. In steps of ten, that is quickly done, and it matters more than the name of the
             method.""", dict(type="grid", rows=[["2.302", "2.278", "1.054", "0.056"], ["0.482", "0.052", "0.032", "2.322"]], row_labels=["plain steps", "Adam"], col_labels=["tiny", "small", "medium", "large"], cell_w=92, marks={"0,0": "bad", "0,1": "bad", "0,2": "hi", "0,3": "ok", "1,0": "hi", "1,1": "ok", "1,2": "ok", "1,3": "bad"}, title="loss after ten rounds: low is good"), "each one needs his own step size"),
        step("A plan for the steps", "A plan for the steps",
             """Nobody has to walk at the same speed all day. In the morning, your legs are stiff, so you begin with small steps. Then you walk briskly. Towards the evening, close to the goal, you get more and more careful. In the library, that is a plan which sets the step size anew before each step. It begins small, rises quickly, and then sinks softly to zero. With this plan, Adam's loss is three times smaller than without it, and he reads almost ninety-seven percent. It costs nothing, just two
             lines.""", dict(type="chart", x=(0, 100), y=(0, .0105), xlabel="step", ylabel="step size", xticks=[(1, "start"), (50, "middle"), (100, "end")], yticks=[], lines=[([(i, .01 * i / 10) for i in range(1, 11)] + [(10 + j, .005 * (1 + cos(3.14159 * j / 90))) for j in range(0, 91, 3)], "ok")]), "warm up, walk briskly, and end carefully"),
        step("How large a handful", "How many do you ask?",
             """Before each step, the network looks at a handful of digits and asks them for the way. How large should this handful be? With eight digits, the advice is a bit shaky, but there are many steps in each round. With two hundred and fifty-six, the advice is precise, but there are only a few steps. After five rounds, those with eight have reached ninety-five percent, and those with two hundred and fifty-six only eighty-four. So it is better to ask a few people often than everybody only once. In practice, people take as many as the machine can handle at
             once, and then make the steps larger.""", bars([("8 at once", 95.4, "ok", "95.4%"), ("32 at once", 94.4, "ok", "94.4%"), ("256 at once", 83.6, "bad", "83.6%")], w=300, top=100, title="read correctly after five rounds"), "many quick steps beat a few precise ones"),
        step("The same race for all", "A small pull towards zero",
             """There is a relative of Adam that is used for nearly all large models. It adds one small thing: after each step, all weights are pulled a tiny bit towards zero. You know this idea. Large weights must be worth it, or they shrink. In our small race, there is hardly any difference, because the training is so short. With models that learn for weeks, it helps them not to learn everything by heart. When you read that a large model was trained with Adam W, you now know what it
             means.""", flow(("a step like Adam", "cold"), ("a small pull to zero", "hi"), ("smaller weights", "ok"), box_w=175), "weights must be worth their size"),
        step("A plan for the steps", "What to remember",
             """To sum up. In the library, an optimiser is just one line. More important than its name is the size of the steps, so try a few, always ten times larger or smaller. Give the steps a plan: a short warm-up, and then smaller and smaller. Take handfuls that are not too large, or make the steps larger as well. If you do not know where to begin, take Adam with the small pull towards zero, and such a plan. And change only one thing at a time, or you will never know what
             helped.""", flow(("a good step size", "hi"), ("a plan", "cold"), ("small handfuls", "ok"), box_w=160), "the step size matters more than the name"),
    ]
