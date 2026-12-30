"""The story of a neuron that learns when to go for a walk."""

from course import bars, flow, step

TITLE = "Perceptron"
SUBTITLE = "One neuron says yes or no. It learns only when it is wrong, and there is a puzzle that it can never solve."
ABOUT = """
Everything that is called artificial intelligence today is made of this one small part, copied billions of times. It takes a few numbers, weighs each of them, adds them up, and says yes if the sum is large enough.

It learns with a rule that a child could follow: if you were right, change nothing. If you were wrong, move your weights a little towards the truth.
"""
WORDS = [("neuron", "weighs its inputs, adds them up, and decides"), ("weight", "how important an input is, and in which direction"), ("bias", "how much the neuron leans towards yes, before it has seen anything"), ("epoch, or round", "going through all examples once"), ("linearly separable", "a straight line can divide yes from no")]
CODE = ["Neuron"]
CASES = [("Time to learn, n examples, k inputs, r rounds", "O(n · k): right from the start", "O(n · k · r)", "never finished, if no straight line exists"), ("Time for one answer", "O(k)", "O(k)", "O(k)"), ("Space", "O(k)", "O(k)", "O(k)")]
NOTE = "If a straight line can divide the examples, this rule surely finds one after a limited number of mistakes. That was proved in 1962."
MISTAKES = [("Forgetting the bias", "Then the line must always go through zero"), ("Waiting for a perfect round that never comes", "Set a limit for the rounds"), ("Thinking of a real brain cell", "It is a very rough copy. Planes do not flap their wings either.")]
USE = ["To understand the smallest part of every network"]
AVOID = ["Real tasks: logistic regression does the same, and also says how sure it is"]
EXERCISES = [("The weights are +2, +1 and -2, the bias is 0. It is sunny, and you are tired. What does the neuron say?", "2 - 2 = 0, which is not above zero: home."), ("Which weights solve \"both are needed\"?", "For example +1 and +1, with a bias of -1.5."), ("Why can no line solve \"one, but not both\"?", "The two yes points lie on opposite corners. Every line that has both on one side also has a no there.")]
SOURCES = ["Rosenblatt, *The Perceptron*, 1958; Novikoff, 1962, for the proof; Minsky and Papert, *Perceptrons*, 1969, for the puzzle."]
HERO = 1


def neuron_picture(marks=("ok", "ok", "bad"), out="ok"):
    return dict(type="tree", nodes=[("n", "add up, then decide", out), ("a", "sunny: +2", marks[0]), ("b", "a friend: +1", marks[1]), ("c", "tired: -2", marks[2])], edges=[("n", "a"), ("n", "b"), ("n", "c")])


def corners(rule, lines=(), title=""):
    return dict(type="chart", x=(-.4, 1.4), y=(-.4, 1.4), w=230, h=230, xticks=[], yticks=[], r=10, title=title, lines=list(lines), points=[(a, b, "ok" if rule(a, b) else "bad") for a in (0, 1) for b in (0, 1)])


def steps():
    return [
        step("Eight days", "Shall we go for a walk?",
             """You want to know whether to go for a walk today. Three things matter to you. Is the sun shining? Does a friend come along? And are you tired? Over eight days, you wrote down what you did. With sun and a friend, you always went, even when you were tired. Without either of them, you stayed at home. You never thought about a rule. But there is one behind it, and a tiny machine is going to find it. This machine is a single artificial neuron, the smallest part of every modern
             network.""", dict(type="grid", rows=[["1", "1", "0", "walk"], ["1", "0", "0", "walk"], ["0", "0", "0", "home"], ["1", "1", "1", "walk"], ["1", "0", "1", "home"]], col_labels=["sunny", "a friend", "tired", ""], cell_w=88, marks={"0,3": "ok", "1,3": "ok", "2,3": "bad", "3,3": "ok", "4,3": "bad"}), "five of the eight days"),
        step("A decision", "A neuron weighs",
             """What does a neuron do? It gives each question a weight. Sun gets plus two, because it is important to you. A friend gets plus one. Being tired gets minus two, because it speaks against it. Now a day comes with all three. Two plus one, minus two, makes plus one. That is above zero, so the answer is yes: go for a walk. If the sum is zero or less, you stay at home. There is nothing more to it. Weigh, add, and decide. The whole knowledge of the neuron lies in its
             weights.""", neuron_picture(), "two, plus one, minus two: above zero, so walk"),
        step("The first mistake", "Learning from a mistake",
             """But where do the weights come from? In the beginning, all of them are zero, and the neuron always says no. The first day is sunny, and a friend comes along. The neuron says: stay at home. Wrong! You went for a walk. So we push the weights a little in the right direction. Everything that was there on this day gets one more: the sun, the friend, and also the general mood, which is called the bias. Being tired was not part of it, so it stays as it is. If the answer is right, we change nothing at all.""",
             bars([("sunny", 1, "ok", "0 becomes +1"), ("a friend", 1, "ok", "0 becomes +1"), ("tired", 0, None, "stays 0"), ("the mood", 1, "ok", "0 becomes +1")], w=230), "only what was there gets changed"),
        step("Round by round", "Round by round",
             """Now we show it the eight days, one after another. In the first round, it makes three mistakes. We begin again from the front. In the next round, there are two, then one, and then none. The neuron has understood you! It has learned: sun plus two, friend plus one, tired minus two. Nobody told it that. For such a neuron, there is a wonderful promise, and it is proved. If a solution exists at all, then it will surely find one.""",
             bars([("at first", 3, "bad", "3 mistakes"), ("then", 2, "hi", "2 mistakes"), ("then", 1, "hi", "1 mistake"), ("at last", 0, "ok", "none")], w=300), "after four rounds, everything is right"),
        step("The puzzle", "What it can learn",
             """If there are only two questions, you can draw what a neuron does. Each day is a point, and the neuron draws a straight line. On one side it says yes, and on the other no. Take the rule that one of both is enough. The line separates one corner from the other three. That works. Or the rule that both are needed. Then the line runs in front of the last corner. That works, too. Learning means nothing more than turning and moving this line until it is in the right
             place.""", dict(type="group", items=[corners(lambda a, b: a or b, [([(-.3, .8), (.8, -.3)], "cold")], "one is enough"), corners(lambda a, b: a and b, [([(.2, 1.35), (1.35, .2)], "cold")], "both are needed")]), "a neuron draws one straight line"),
        step("The puzzle", "The puzzle",
             """And now a rule that sounds harmless. One of both, but not both. You know it from a light with two switches: every switch turns it on or off. The neuron learns and learns. After a hundred rounds, it still makes four mistakes, and it will never stop. Take a pencil and try it. The two green corners lie across from each other, and so do the two red ones. No straight line in the world can separate them! When this became known in the nineteen sixties, many people lost faith in such
             machines.""", corners(lambda a, b: a != b, [], "one, but not both"), "no straight line can separate them"),
        step("A decision", "What to remember",
             """To sum up. A neuron weighs its inputs, adds them up, and says yes if the sum is above zero. It learns only from mistakes: whatever was there is pushed a little towards the truth. If a straight line can divide yes from no, it will surely find one. If not, it goes round in circles for ever. One neuron alone is not very clever. But what if several of them work together? Then the puzzle with the two switches suddenly becomes
             easy.""", flow(("weigh", "cold"), ("add up", "hi"), ("yes or no", "ok"), box_w=140), "weigh, add up, decide"),
    ]
